# review entries/2026-12-24/cve-2026-125351-ibm-verify-identity-access-unauthenticated.md against f55a481b5f06b4880e0759331a3fcb67f524048e for 2026-12-26T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 1/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-125351, IBM Verify Identity Access: flaws could allow unauthenticated command execution and authentication bypass"
    5  headline: "NCSC-NL expects attacks on IBM Verify Identity Access flaws: upgrade ahead of the regular cycle"
    6  summary: >
    7    NCSC-NL expects exploitation attempts against flaws in IBM Verify Identity Access and Security Verify Access
    8    that need no login, among them CVE-2026-17205. Another flaw, CVE-2026-125351, could let unauthenticated
    9    attackers run commands. Upgrade to 11.0.4 or 10.0.9.5.
   10  discovered_at: "2026-12-24T04:34:29Z"
   11  updated_at: "2026-12-26T04:31:53Z"
   12  event_date: "2026-12-21"
   13  run_id: 2026-12-24T0355Z-intel
   14  priority: high
   15  immediate_action: null
   16  tags: [vulnerabilities, rce, auth-bypass, pre-auth, identity, patch-available]
   17  regions: [global]
   18  sectors: [public-sector, finance]
   19  entities: [product:ibm-verify-identity-access]
   20  techniques: [T1190, T1059]
   21  affected_products: ["IBM Verify Identity Access", "IBM Security Verify Access"]
   22  cves:
   23    - id: CVE-2026-125351
   24      cvss: "9.8"
   25      epss: null
   26      type: rce
   27      vector: zero-click
   28      auth: pre-auth
   29      status: [patch-available]
   30      affected: "10.0 to 10.0.9.4 IF1; 11.0 to 11.0.3.2 IF1"
   31      fixed: "10.0.9.5; 11.0.4"
   32    - id: CVE-2026-17205
   33      cvss: "9.8"
   34      epss: null
   35      type: auth-bypass
   36      vector: zero-click
   37      auth: pre-auth
   38      status: [patch-available]
   39      affected: "10.0 to 10.0.9.4 IF1; 11.0 to 11.0.3.2 IF1"
   40      fixed: "10.0.9.5; 11.0.4"
   41    - id: CVE-2026-16820
   42      cvss: "9.1"
   43      epss: null
   44      type: auth-bypass
   45      vector: zero-click
   46      auth: pre-auth
   47      status: [patch-available]
   48      affected: "10.0 to 10.0.9.4 IF1; 11.0 to 11.0.3.2 IF1"
   49      fixed: "10.0.9.5; 11.0.4"
   50    - id: CVE-2026-19495
   51      cvss: "9.1"
   52      epss: null
   53      type: auth-bypass
   54      vector: zero-click
   55      auth: pre-auth
   56      status: [patch-available]
   57      affected: "10.0 to 10.0.9.4 IF1; 11.0 to 11.0.3.2 IF1"
   58      fixed: "10.0.9.5; 11.0.4"
   59    - id: CVE-2026-13261
   60      cvss: "9.1"
   61      epss: null
   62      type: auth-bypass
   63      vector: zero-click
   64      auth: pre-auth
   65      status: [patch-available]
   66      affected: "10.0 to 10.0.9.4 IF1; 11.0 to 11.0.3.2 IF1"
   67      fixed: "10.0.9.5; 11.0.4"
   68    - id: CVE-2026-16995
   69      cvss: "9.0"
   70      epss: null
   71      type: deserialization
   72      vector: zero-click
   73      auth: pre-auth
   74      status: [patch-available]
   75      affected: "10.0 to 10.0.9.4 IF1; 11.0 to 11.0.3.2 IF1"
   76      fixed: "10.0.9.5; 11.0.4"
   77  sources:
        … 3 sources record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 78-89
   90    - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597"
   91      publisher: "NCSC-NL (NCSC-2026-0597)"
   92      date: "2026-12-24"
   93      role: corroborating
   94  closed_sources: []
   95  evidence:
        … 1 evidence record(s) unchanged since f55a481b5f06b4880e0759331a3fcb67f524048e, lines 96-97
   98    - quote: "acht het NCSC het aannemelijk dat kwaadwillenden pogingen tot misbruik zullen ondernemen."
   99      publisher: "NCSC-NL (NCSC-2026-0597)"
  100      source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597"
  101  verification: single-source
  102  sourcing_note: >
  103    IBM is the only source on the flaws in its own product; CISA's catalogue is cited only for the bundled Brotli decoder's exploitation status.
  104  confidence: high
  105  references: [2026-10-24/cve-2026-111497-node2shell-brotli-decoder-rce-nodejs-pypi]
  106  deep_dive: false
  107  deep_dive_category: null
  108  org_triage: null
  109  classification:
  110    reliability: A
  111    credibility: 2
  112  watchlist_hit: false
  113  actions:
  114    - "Upgrade IBM Verify Identity Access to 11.0.4 or Security Verify Access to 10.0.9.5 ahead of the regular cycle, internet-reachable instances first."
  115  updates:
  116    - at: "2026-12-26T04:31:53Z"
  117      run_id: 2026-12-26T0355Z-intel
  118      type: update
  119      change:
  120        kind: priority
  121        line: "Raised to high: NCSC-NL expects exploitation attempts on flaws that need no login. Upgrade ahead of the regular cycle."
  122      summary: >
  123        NCSC-NL expects exploitation attempts against the second bulletin's flaws and rates both likelihood
  124        and damage high, pointing to the product's role in authentication and the unauthenticated remote
  125        reach of CVE-2026-17205, CVE-2026-16820, CVE-2026-19495 and CVE-2026-16995.
  126      fields: [evidence, headline, priority, sources, summary, body]
  127  migrated_from: null
  128  ---
  129  
  130  IBM Verify Identity Access and IBM Security Verify Access have a flaw, CVE-2026-125351 (CVSS 3.1 9.8), in which improper neutralisation of special elements in a template engine could let a remote attacker run system commands without authenticating ([IBM, 2026-12-21](https://www.ibm.com/support/pages/node/7301976)). A second bulletin fixes, among others, flaws that could allow authentication bypass through improper certificate validation (CVE-2026-17205, 9.8), impersonation through user-controlled attributes (CVE-2026-16820, 9.1), security-token forging (CVE-2026-19495, 9.1), in certain configurations weaker than expected cryptographic validation of user data (CVE-2026-13261, 9.1) and code execution through Java deserialisation (CVE-2026-16995, 9.0) ([IBM, 2026-12-21](https://www.ibm.com/support/pages/node/7301977)). The first bulletin also updates bundled components, among them the Brotli decoder flaw CVE-2026-111497 ([IBM, 2026-12-21](https://www.ibm.com/support/pages/node/7301976)), which CISA lists as exploited ([CISA KEV, 2026-12-23](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)). Neither bulletin states exploitation of the product.
  131  
  132  **Exposure:** IBM Security Verify Access 10.0 to 10.0.9.4 IF1 and IBM Verify Identity Access 11.0 to 11.0.3.2 IF1, fixed in 10.0.9.5 and 11.0.4, with no workaround ([IBM, 2026-12-21](https://www.ibm.com/support/pages/node/7301976)).
  133  
  134  **Detection:** on unpatched appliances, runtime logs for requests to the appliance that carry template expressions, and sessions or tokens issued without a matching authentication event.
  135  
  136  **Defender takeaway:** patch ahead of the regular cycle; a flaw that could let unauthenticated attackers run system commands should not wait for it.
  137  
  138  ## Update — 2026-12-26T04:31:53Z
  139  
  140  NCSC-NL expects exploitation attempts against the second bulletin's flaws and rates both likelihood and damage high, pointing to the product's role in authentication and the unauthenticated remote reach of CVE-2026-17205, CVE-2026-16820, CVE-2026-19495 and CVE-2026-16995 ([NCSC-NL, 2026-12-24](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597)). It notes that IBM reports no observed exploitation or attempts ([NCSC-NL, 2026-12-24](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597)). Its advisory references only the second bulletin ([NCSC-NL, 2026-12-24](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f55a481b5f06b4880e0759331a3fcb67f524048e: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-125351, IBM Verify Identity Access: flaws could allow unauthent
headline: [-"IBM fixes flaws that could let unauthenticated attackers run commands or bypass authentication in-]{+"NCSC-NL expects attacks on IBM+} Verify Identity [-Access"-]{+Access flaws: upgrade ahead of the regular cycle"+}
@@ -7,3 +7,3 @@ summary: >
  {+NCSC-NL expects exploitation attempts against flaws in+} IBM Verify Identity Access and Security Verify Access[-have a flaw (CVE-2026-125351, CVSS 9.8)-]
  that {+need no login, among them CVE-2026-17205. Another flaw, CVE-2026-125351,+} could let unauthenticated
  attackers run [-system commands, and further flaws that could allow authentication bypass (up-]{+commands. Upgrade+} to[-CVSS 9.8). Fixed in-] 11.0.4 [-and 10.0.9.5; IBM lists no workaround and states no exploitation.-]{+or 10.0.9.5.+}
@@ -11 +11 @@ discovered_at: "2026-12-24T04:34:29Z"
updated_at: [-null-]{+"2026-12-26T04:31:53Z"+}
@@ -14 +14 @@ run_id: 2026-12-24T0355Z-intel
priority: [-notable-]{+high+}
@@ -89,0 +90,4 @@ sources:
  {+- url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597"+}
{+    publisher: "NCSC-NL (NCSC-2026-0597)"+}
{+    date: "2026-12-24"+}
{+    role: corroborating+}
@@ -93,0 +98,3 @@ evidence:
  {+- quote: "acht het NCSC het aannemelijk dat kwaadwillenden pogingen tot misbruik zullen ondernemen."+}
{+    publisher: "NCSC-NL (NCSC-2026-0597)"+}
{+    source_url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597"+}
@@ -108 +115,12 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-26T04:31:53Z"+}
{+    run_id: 2026-12-26T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: priority+}
{+      line: "Raised to high: NCSC-NL expects exploitation attempts on flaws that need no login. Upgrade ahead of the regular cycle."+}
{+    summary: >+}
{+      NCSC-NL expects exploitation attempts against the second bulletin's flaws and rates both likelihood+}
{+      and damage high, pointing to the product's role in authentication and the unauthenticated remote+}
{+      reach of CVE-2026-17205, CVE-2026-16820, CVE-2026-19495 and CVE-2026-16995.+}
{+    fields: [evidence, headline, priority, sources, summary, body]+}
@@ -118,0 +137,4 @@ IBM Verify Identity Access and IBM Security Verify Access have a flaw, CVE-2026-

{+## Update — 2026-12-26T04:31:53Z+}

{+NCSC-NL expects exploitation attempts against the second bulletin's flaws and rates both … (57 words, whole in the current state above) … attempts ([NCSC-NL, 2026-12-24](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597)). Its advisory references only the second bulletin ([NCSC-NL, 2026-12-24](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0597)).+}

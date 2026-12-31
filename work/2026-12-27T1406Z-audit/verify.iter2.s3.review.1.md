# review entries/2026-07-08/cve-2026-55255-langflow-idor-kev-chained-with-rce.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-55255 — Langflow cross-tenant IDOR now CISA KEV-listed, exploited beside the pre-auth RCE CVE-2026-33017"
    5  headline: "Langflow IDOR (CVE-2026-55255) hits KEV; one operator used it beside the RCE CVE-2026-33017 on the same host"
    6  summary: >
    7    CVE-2026-55255 is an IDOR in Langflow's OpenAI-responses endpoint that lets an authenticated caller who has another tenant's flow UUID run that flow, with the credentials embedded in it. CISA added it to KEV on 7 July; Sysdig observed a single operator using it and the already-KEV'd unauthenticated RCE CVE-2026-33017 against the same host. Any self-hosted Langflow below 1.9.1, especially multi-tenant, must patch now.
    8  discovered_at: "2026-07-08T20:35:00Z"
    9  updated_at: null
   10  event_date: 2026-07-07
   11  run_id: 2026-07-08T2009Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags:
   15    - vulnerabilities
   16    - actively-exploited
   17    - cisa-kev
   18    - auth-bypass
   19    - rce
   20    - patch-available
   21  regions:
   22    - global
   23  sectors:
   24    - technology
   25  entities: []
   26  techniques: [T1190]
   27  cves:
   28    - id: CVE-2026-55255
   29      cvss: "9.9"
   30      epss: null
   31      type: auth-bypass
   32      vector: zero-click
   33      auth: post-auth
   34      status:
   35        - exploited
   36        - cisa-kev
   37        - patch-available
   38      affected: "Langflow < 1.9.1"
   39      fixed: "1.9.1"
   40    - id: CVE-2026-33017
   41      cvss: "9.3"
   42      epss: null
   43      type: rce
   44      vector: zero-click
   45      auth: pre-auth
   46      status:
   47        - exploited
   48        - cisa-kev
   49        - patch-available
   50      affected: "Langflow (pre-fix)"
   51      fixed: "patched (KEV since 2026-03)"
   52  sources:
        … 1 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 53-56
   57    - url: "https://github.com/langflow-ai/langflow/security/advisories/GHSA-qrpv-q767-xqq2"
   58      publisher: "Langflow (maintainer advisory)"
   59      date: "2026-06-19"
   60      role: primary
   61    - url: "https://github.com/advisories/GHSA-qrpv-q767-xqq2"
   62      publisher: "GitHub Advisory Database"
   63      date: "2026-06-19"
   64      role: corroborating
        … 1 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 65-68
   69  closed_sources: []
   70  evidence:
        … 2 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 71-74
   75  verification: multi-source
   76  sourcing_note: null
   77  confidence: high
   78  references:
   79    - "2026-07-04/jadepuffer-agentic-llm-ransomware-langflow-rce"
   80  deep_dive: false
   81  deep_dive_category: null
   82  org_triage: null
   83  classification:
   84    reliability: B
   85    credibility: 2
   86  watchlist_hit: false
   87  actions:
   88    - "Upgrade every self-hosted Langflow to ≥ 1.9.1 now; rotate any LLM-provider or cloud credentials embedded in flows on instances that were internet-exposed."
   89    - "On multi-tenant/managed Langflow, additionally authorize or restrict the /api/v1/flows/ listing endpoint — the IDOR is inert without the UUID enumeration it provides."
   90  updates:
   91    - at: "2026-12-31T07:44:21Z"
   92      run_id: 2026-12-27T1406Z-audit
   93      type: correction
   94      summary: >
   95        The operator ran the two flaws as separate plays against one host and did not chain them. The score
   96        is disputed: the maintainer and Sysdig give 9.9, GitHub's reviewed advisory 8.4.
   97      fields: [body, classification, cves, headline, sources, summary, techniques, title]
   98  migrated_from: null
   99  ---
  100  
  101  CVE-2026-55255 is an insecure-direct-object-reference flaw (CWE-639) in Langflow's OpenAI-Responses-compatible endpoint `POST /api/v1/responses`: the helper `get_flow_by_id_or_endpoint_name` (helpers/flow.py) resolves a flow by UUID with no `user_id` ownership check, so any authenticated caller who obtains another user's flow UUID can execute that user's flow — including whatever LLM-provider or cloud credentials are embedded in it ([Sysdig, 2026-06-26](https://www.sysdig.com/blog/understanding-langflow-cve-2026-55255-and-why-higher-cvss-vulnerabilities-arent-always-the-most-exploited)). Sysdig rates it CVSS 9.9 because it crosses the tenant boundary ([Sysdig, 2026-06-26](https://www.sysdig.com/blog/understanding-langflow-cve-2026-55255-and-why-higher-cvss-vulnerabilities-arent-always-the-most-exploited)). Sysdig's Threat Research Team observed a single financially-motivated operator on 25 June 2026 run a scripted playbook against one exposed instance — enumerate flow UUIDs via `GET /api/v1/flows/`, then the IDOR with an `input` resembling a prompt-injection string — followed by repeated waves of the already-KEV-listed unauthenticated RCE CVE-2026-33017 (`build_public_tmp`) to plant a loader. CISA has added CVE-2026-55255 to its catalog of exploited vulnerabilities ([BleepingComputer, 2026-07-08](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-prioritize-patching-langflow-auth-bypass-flaw/)). Sysdig's load-bearing lesson is that the *lower*-scoring RCE dominated actual attacker effort because it needs no valid flow ID and is a strict superset of the IDOR on a single-tenant deployment; the IDOR matters distinctly only on multi-tenant/managed Langflow, where it crosses the tenant boundary at the application layer with no sandbox escape. **Defender takeaway:** Langflow builds AI-agent and RAG pipelines, so its flows often hold provider and cloud credentials. Hunt for the enumerate-then-invoke sequence (`GET /api/v1/flows/` immediately followed by `POST /api/v1/responses` referencing a just-enumerated UUID) regardless of source IP, and treat any exposed pre-1.9.1 instance's embedded credentials as compromised.
  102  
  103  ## Correction — 2026-12-31T07:44:21Z
  104  
  105  The operator ran the two flaws as separate plays against one host and did not chain them. The IDOR needs a valid flow UUID, which cannot be guessed and which this operator read from the flow list first ([Sysdig, 2026-06-26](https://www.sysdig.com/blog/understanding-langflow-cve-2026-55255-and-why-higher-cvss-vulnerabilities-arent-always-the-most-exploited)). Its score is disputed: the maintainer gives 9.9 ([Langflow, 2026-06-19](https://github.com/langflow-ai/langflow/security/advisories/GHSA-qrpv-q767-xqq2)), and GitHub's reviewed advisory, updated on 16 December, gives 8.4 because it rates the attack as harder ([GitHub Advisory Database, 2026-06-19](https://github.com/advisories/GHSA-qrpv-q767-xqq2)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-55255 — Langflow cross-tenant IDOR now CISA KEV-listed, [-chained with-]{+exploited beside+} the pre-auth RCE CVE-2026-33017"
headline: "Langflow IDOR (CVE-2026-55255) hits KEV;[-Sysdig shows-] one operator [-chaining-]{+used+} it [-with-]{+beside+} the RCE [-CVE-2026-33017"-]{+CVE-2026-33017 on the same host"+}
@@ -7 +7 @@ summary: >
  CVE-2026-55255 is an IDOR in Langflow's OpenAI-responses endpoint that lets [-any-]{+an+} authenticated caller [-run-]{+who has+} another tenant's flow [-— and any-]{+UUID run that flow, with the+} credentials embedded in it. CISA added it to KEV on 7 July; Sysdig observed a single operator [-chaining-]{+using+} it [-with-]{+and+} the already-KEV'd unauthenticated RCE [-CVE-2026-33017.-]{+CVE-2026-33017 against the same host.+} Any self-hosted Langflow below 1.9.1, especially multi-tenant, must patch now.
@@ -8,0 +9 @@ discovered_at: "2026-07-08T20:35:00Z"
{+updated_at: null+}
@@ -24,0 +26 @@ entities: []
{+techniques: [T1190]+}
@@ -27 +29 @@ cves:
    cvss: [-"8.4"-]{+"9.9"+}
@@ -54,0 +57,8 @@ sources:
  {+- url: "https://github.com/langflow-ai/langflow/security/advisories/GHSA-qrpv-q767-xqq2"+}
{+    publisher: "Langflow (maintainer advisory)"+}
{+    date: "2026-06-19"+}
{+    role: primary+}
{+  - url: "https://github.com/advisories/GHSA-qrpv-q767-xqq2"+}
{+    publisher: "GitHub Advisory Database"+}
{+    date: "2026-06-19"+}
{+    role: corroborating+}
@@ -68 +77,0 @@ confidence: high
[-update_of: null-]
@@ -74 +83,3 @@ org_triage: null
classification:
  [-null-]{+reliability: B+}
{+  credibility: 2+}
@@ -78,0 +90,8 @@ actions:
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The operator ran the two flaws as separate plays against one host and did not chain them. The score+}
{+      is disputed: the maintainer and Sysdig give 9.9, GitHub's reviewed advisory 8.4.+}
{+    fields: [body, classification, cves, headline, sources, summary, techniques, title]+}
@@ -82 +101,5 @@ migrated_from: null
… LLM-provider or cloud credentials are embedded in it ([Sysdig, 2026-06-26](https://www.sysdig.com/blog/understanding-langflow-cve-2026-55255-and-why-higher-cvss-vulnerabilities-arent-always-the-most-exploited)).[-NVD scores it 8.4; the GitHub Security Advisory (GHSA-qrpv-q767-xqq2) and-] Sysdig [-rate-]{+rates it CVSS 9.9 because it crosses+} the [-scope-changed vector at 9.9.-]{+tenant boundary ([Sysdig, 2026-06-26](https://www.sysdig.com/blog/understanding-langflow-cve-2026-55255-and-why-higher-cvss-vulnerabilities-arent-always-the-most-exploited)).+} Sysdig's Threat Research Team observed a single financially-motivated operator on … already-KEV-listed unauthenticated RCE CVE-2026-33017 (`build_public_tmp`) to plant a loader. CISA {+has+} added CVE-2026-55255 to [-KEV on 7 July 2026-]{+its catalog of exploited vulnerabilities+} ([BleepingComputer, 2026-07-08](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-prioritize-patching-langflow-auth-bypass-flaw/)). Sysdig's load-bearing lesson is that the *lower*-scoring RCE … the application layer with no sandbox escape. **Defender takeaway:** Langflow [-is widely self-hosted for internal AI/RAG-]{+builds AI-agent and RAG+} pipelines, [-including in EU public-sector data-science environments; hunt-]{+so its flows often hold provider and cloud credentials. Hunt+} for the enumerate-then-invoke sequence (`GET /api/v1/flows/` immediately followed by `POST …

{+## Correction — 2026-12-31T07:44:21Z+}

{+The operator ran the two flaws as separate plays against one host … (71 words, whole in the current state above) … 8.4 because it rates the attack as harder ([GitHub Advisory Database, 2026-06-19](https://github.com/advisories/GHSA-qrpv-q767-xqq2)).+}

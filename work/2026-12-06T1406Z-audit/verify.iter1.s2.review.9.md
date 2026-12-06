# review entries/2026-11-24/f5-big-ip-six-unauth-tmm-stack-overflows-engineering-hotfix.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 4/4, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "F5 BIG-IP: six unauthenticated stack overflows rated CVSS 9.8 (CVE-2026-123637, CVE-2026-116953, CVE-2026-120285, CVE-2026-120292, CVE-2026-120722, CVE-2026-121805) crash TMM and may allow code execution where an iRule command or APM policy is configured; fixed only by engineering hotfixes, no exploitation reported"
    5  headline: "F5 BIG-IP: six unauth CVSS 9.8 TMM overflows, fixed only by engineering hotfixes; check iRule and APM use"
    6  summary: >
    7    F5's 2026-11-18 notification includes six BIG-IP flaws that an unauthenticated remote attacker can use to terminate the Traffic Management Microkernel and that F5 says may allow remote code execution, each CVSS 3.1 9.8 and each needing a specific virtual-server configuration: one of five iRule commands, or an APM per-request policy that includes both the Client Information and Endpoint Security agents. BIG-IP 21.1, 17.5 and 17.1 are affected, no scheduled release carries the fix and F5 lists no workaround, so the fix is an engineering hotfix from F5; none of F5's advisories says the flaws are exploited.
    8  discovered_at: "2026-11-24T04:32:40Z"
    9  updated_at: null
   10  event_date: "2026-11-18"
   11  run_id: 2026-11-24T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, pre-auth, rce, dos, patch-available]
   15  regions: [global]
   16  sectors: []
   17  entities: ["product:f5-big-ip", "product:f5-big-ip-access-policy-manager-apm", "product:f5-big-ip-next-for-kubernetes"]
   18  techniques: [T1190, T1499.004]
   19  affected_products: ["F5 BIG-IP", "F5 BIG-IP Access Policy Manager (APM)", "F5 BIG-IP Next for Kubernetes"]
   20  cves:
   21    - id: CVE-2026-123637
   22      cvss: "9.8"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [patch-available]
   28      affected: "BIG-IP 21.1.x, 17.5.x and 17.1.x with APM provisioned and a per-request policy that includes the Client Information and Endpoint Security agents"
   29      fixed: "engineering hotfixes BIGIP-21.1.0.4.0.19.3-ENG, BIGIP-17.5.1.11.0.61.12-ENG or BIGIP-17.5.1.10.0.80.35-ENG, BIGIP-17.1.3.7.0.21.4-ENG or BIGIP-17.1.3.6.0.14.20-ENG"
   30    - id: CVE-2026-116953
   31      cvss: "9.8"
   32      epss: null
   33      type: memory-corruption
   34      vector: zero-click
   35      auth: pre-auth
   36      status: [patch-available]
   37      affected: "BIG-IP 21.1.x, 17.5.x and 17.1.x and BIG-IP Next for Kubernetes 2.2.0 to 2.4.2 with an iRule that uses GENERICMESSAGE::route on client traffic"
   38      fixed: "the BIG-IP engineering hotfixes above; BNK-2.4.2-EHF1, BNK-2.3.4-EHF1 or BNK-2.2.5-EHF1 for Next for Kubernetes"
   39    - id: CVE-2026-120285
   40      cvss: "9.8"
   41      epss: null
   42      type: memory-corruption
   43      vector: zero-click
   44      auth: pre-auth
   45      status: [patch-available]
   46      affected: "BIG-IP 21.1.x, 17.5.x and 17.1.x, BIG-IP Next for Kubernetes and BIG-IP CNF 2.2.0 to 2.4.2 with an HTTP profile and an iRule that uses PSC::ip_address"
   47      fixed: "the BIG-IP engineering hotfixes above; BNK-2.4.2-EHF1, BNK-2.3.4-EHF1 or BNK-2.2.5-EHF1 (CNF-2.4.2-EHF1, CNF-2.3.4-EHF1 or CNF-2.2.5-EHF1 for CNF)"
   48    - id: CVE-2026-120292
   49      cvss: "9.8"
   50      epss: null
   51      type: memory-corruption
   52      vector: zero-click
   53      auth: pre-auth
   54      status: [patch-available]
   55      affected: "BIG-IP 21.1.x, 17.5.x and 17.1.x and BIG-IP Next for Kubernetes 2.2.0 to 2.4.2 with an HTTP profile and an iRule that uses MR::message route"
   56      fixed: "the BIG-IP engineering hotfixes above; BNK-2.4.2-EHF1, BNK-2.3.4-EHF1 or BNK-2.2.5-EHF1 for Next for Kubernetes"
   57    - id: CVE-2026-120722
   58      cvss: "9.8"
   59      epss: null
   60      type: memory-corruption
   61      vector: zero-click
   62      auth: pre-auth
   63      status: [patch-available]
   64      affected: "BIG-IP DNS 21.1.x, 17.5.x and 17.1.x and BIG-IP Next for Kubernetes 2.2.0 to 2.4.2 with an iRule that uses DNS::scrape on client traffic"
   65      fixed: "the BIG-IP engineering hotfixes above; BNK-2.4.2-EHF1, BNK-2.3.4-EHF1 or BNK-2.2.5-EHF1 for Next for Kubernetes"
   66    - id: CVE-2026-121805
   67      cvss: "9.8"
   68      epss: null
   69      type: memory-corruption
   70      vector: zero-click
   71      auth: pre-auth
   72      status: [patch-available]
   73      affected: "BIG-IP PEM 21.1.x, 17.5.x and 17.1.x, BIG-IP Next for Kubernetes and BIG-IP CNF 2.2.0 to 2.4.2 with an iRule that uses PEM::subscriber on client traffic"
   74      fixed: "the BIG-IP engineering hotfixes above; BNK-2.4.2-EHF1, BNK-2.3.4-EHF1 or BNK-2.2.5-EHF1 (CNF-2.4.2-EHF1, CNF-2.3.4-EHF1 or CNF-2.2.5-EHF1 for CNF)"
   75  sources:
   76    - url: "https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4723"
   77      publisher: "BSI CERT-Bund (WID-SEC-2026-4723)"
   78      date: "2026-11-23"
   79      role: primary
   80    - url: "https://advisories.ncsc.nl/advisory?id=NCSC-2026-0508"
   81      publisher: "NCSC-NL (NCSC-2026-0508)"
   82      date: "2026-11-19"
   83      role: primary
   84    - url: "https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html"
   85      publisher: "The Hacker News"
   86      date: "2026-11-18"
   87      role: corroborating
   88  closed_sources: []
   89  evidence:
        … 4 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 90-102
  103  verification: multi-source
  104  sourcing_note: >
  105    All three sources derive from F5's single security notification (K000164058), whose K-articles were not available. The affected branches, BIG-IP hotfix build names and CVSS 3.1 scores are F5 CVE-record data; the Next for Kubernetes and CNF hotfix names come from The Hacker News. The Hacker News reports that F5's advisory lists BIG-IP CNF as not vulnerable to CVE-2026-120722 while its CVE record lists CNF as affected, so CNF is left out of that record. BSI dates its advisory 2026-11-23, after F5's 2026-11-18 publication.
  106  confidence: high
  107  references: []
  108  deep_dive: false
  109  deep_dive_category: null
  110  org_triage: null
  111  classification:
  112    reliability: A
  113    credibility: 2
  114  watchlist_hit: false
  115  actions:
  116    - "On every BIG-IP, list the virtual servers whose iRules call GENERICMESSAGE::route, PSC::ip_address, MR::message route, DNS::scrape or PEM::subscriber and the APM per-request policies that include both the Client Information and Endpoint Security agents, internet-facing ones first, and apply the matching engineering hotfix on each such system on 21.1, 17.5 or 17.1 (a system on a custom engineering hotfix needs a new one from F5 support), because F5 lists no workaround and no scheduled release carries the fix."
  117  updates:
  118  … 2026-11-29T14:53:50Z improvement: F5's advisory lists BIG-IP CNF as not vulnerable to CVE-2026-120722 while its CVE record lists CNF as affected, so a CNF deployment with an iRule that uses DNS::scrape is not shown to be safe.
  125    - at: "2026-12-06T15:01:10Z"
  126      run_id: 2026-12-06T1406Z-audit
  127      type: improvement
  128      internal: true
  129      summary: >
  130        Each CVE's affected range now names the 21.1.x, 17.5.x and 17.1.x branches, as F5's CVE records and
  131        the body do, instead of reading as three single releases.
  132      fields: [cves]
  133  migrated_from: null
  134  ---
  135  
  136  F5's security notification of 2026-11-18 lists 22 advisories, 10 of them for NGINX; six BIG-IP flaws among them let an attacker without credentials crash the Traffic Management Microkernel (TMM), disrupting traffic until it restarts, and F5 says they may also allow remote code execution ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)). All six are stack-based buffer overflows in the data plane, which processes almost all of BIG-IP's network traffic, rated CVSS 3.1 9.8 and CVSS 4.0 9.3; the management side is not exposed, and watchTowr's Sina Kheirkhah reported four of them while F5 found the other two ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)). BSI CERT-Bund's advisory, which lists only the APM flaw CVE-2026-123637, says a remote, anonymous attacker can execute arbitrary code (translated from German) ([BSI CERT-Bund, 2026-11-23](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4723)), and NCSC-NL, whose advisory also covers six lower-rated BIG-IP flaws, rates the likelihood medium and the damage high ([NCSC-NL, 2026-11-19](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0508)).
  137  
  138  Each flaw needs a specific configuration on a virtual server: an iRule that uses GENERICMESSAGE::route on client traffic (CVE-2026-116953); an HTTP profile with an iRule that uses PSC::ip_address (CVE-2026-120285) or MR::message route (CVE-2026-120292); an iRule that uses DNS::scrape on client traffic (CVE-2026-120722, BIG-IP DNS) or PEM::subscriber on client traffic (CVE-2026-121805, BIG-IP PEM); or an APM per-request policy that includes both the Client Information and Endpoint Security agents (CVE-2026-123637, APM only) ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)). BIG-IP Next for Kubernetes and, for some of the six, BIG-IP CNF are affected as well, and F5 checks only versions still in technical support, so an older release missing from its tables has not been shown to be safe ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)). For CVE-2026-120722 the sources disagree: F5's advisory lists BIG-IP CNF as not vulnerable, while its CVE record, updated the same day, lists CNF as affected ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)), so a CNF deployment with an iRule that uses DNS::scrape is not shown to be safe.
  139  
  140  No scheduled release is listed as a fix and F5 lists no workaround: the fixes are engineering hotfixes, which F5 says do not receive the QA of scheduled releases, and a system on a custom engineering hotfix needs a new one from F5 support ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)). None of F5's advisories says the six are exploited, and they differ from CVE-2026-94127, the APM flaw F5 disclosed on 2026-09-22 that was later exploited ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)).
  141  
  142  **Exposure:** a BIG-IP on the 21.1, 17.5 or 17.1 branch (BSI's product tree lists builds before the hotfix builds) whose virtual servers use one of those iRule commands or APM policy agents ([BSI CERT-Bund, 2026-11-23](https://wid.cert-bund.de/portal/wid/securityadvisory?name=WID-SEC-2026-4723); [The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)).
  143  
  144  **Detection:** TMM process terminations and restarts and core files in the BIG-IP system logs, tied to the virtual server that carries the affected iRule or policy, follow from the stated impact (traffic disrupted until TMM restarts); no source describes a successful code-execution chain or a post-exploitation artefact ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)).
  145  
  146  **Defender takeaway:** an unauthenticated remote crash of the traffic plane, with possible code execution, can be reached only on the configurations above, so inventory those first and apply the engineering hotfix instead of waiting for a scheduled release; a system on a custom engineering hotfix needs a new one from F5 support ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)).
  147  
  148  ## Improvement — 2026-11-29T14:53:50Z
  149  
  150  For CVE-2026-120722, F5's advisory lists BIG-IP CNF as not vulnerable while its CVE record, updated the same day, lists CNF as affected ([The Hacker News, 2026-11-18](https://thehackernews.com/2026/11/f5-warns-6-critical-big-ip-flaws-can.html)); until F5 reconciles the two, treat a CNF deployment with an iRule that uses DNS::scrape as exposed.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -28 +28 @@ cves:
    affected: "BIG-IP [-21.1.0, 17.5.0-]{+21.1.x, 17.5.x+} and [-17.1.0-]{+17.1.x+} with APM provisioned and a per-request policy that includes the Client Information and Endpoint Security agents"
@@ -37 +37 @@ cves:
    affected: "BIG-IP [-21.1.0, 17.5.0-]{+21.1.x, 17.5.x+} and [-17.1.0-]{+17.1.x+} and BIG-IP Next for Kubernetes 2.2.0 to 2.4.2 with an iRule that uses GENERICMESSAGE::route on client traffic"
@@ -46 +46 @@ cves:
    affected: "BIG-IP [-21.1.0, 17.5.0-]{+21.1.x, 17.5.x+} and [-17.1.0,-]{+17.1.x,+} BIG-IP Next for Kubernetes and BIG-IP CNF 2.2.0 to 2.4.2 with an HTTP profile and an iRule that uses PSC::ip_address"
@@ -55 +55 @@ cves:
    affected: "BIG-IP [-21.1.0, 17.5.0-]{+21.1.x, 17.5.x+} and [-17.1.0-]{+17.1.x+} and BIG-IP Next for Kubernetes 2.2.0 to 2.4.2 with an HTTP profile and an iRule that uses MR::message route"
@@ -64 +64 @@ cves:
    affected: "BIG-IP DNS [-21.1.0, 17.5.0-]{+21.1.x, 17.5.x+} and [-17.1.0-]{+17.1.x+} and BIG-IP Next for Kubernetes 2.2.0 to 2.4.2 with an iRule that uses DNS::scrape on client traffic"
@@ -73 +73 @@ cves:
    affected: "BIG-IP PEM [-21.1.0, 17.5.0-]{+21.1.x, 17.5.x+} and [-17.1.0,-]{+17.1.x,+} BIG-IP Next for Kubernetes and BIG-IP CNF 2.2.0 to 2.4.2 with an iRule that uses PEM::subscriber on client traffic"
@@ -124,0 +125,8 @@ updates:
  {+- at: "2026-12-06T15:01:10Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      Each CVE's affected range now names the 21.1.x, 17.5.x and 17.1.x branches, as F5's CVE records and+}
{+      the body do, instead of reading as three single releases.+}
{+    fields: [cves]+}

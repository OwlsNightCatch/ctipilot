# review entries/2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 4/5, evidence 5/5, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: threat
    4  title: "AI infrastructure as the new control plane: Microsoft confirms three separate intrusions against a LiteLLM gateway, a RAGFlow deployment and a Kestra orchestration environment, converging on credential theft and persistence, with compute monetisation in two of the three"
    5  headline: "Three unrelated AI platforms, three intrusions, one pattern: gateways and orchestrators concentrate the credentials and execution privilege attackers want"
    6  summary: >
    7    Microsoft Threat Intelligence confirms three separate real-world intrusions against exposed AI
    8    infrastructure: a LiteLLM gateway likely compromised through its exposed surface, with CVE-2026-42271 chained with CVE-2026-48710 as the relevant public path, a
    9    RAGFlow deployment reached through an unattributed code-execution path, and a Kestra workflow
   10    environment likely exploited via CVE-2026-49869. Credential harvesting and durable persistence recurred
   11    across all three despite different initial-access paths; compute monetisation followed in the
   12    LiteLLM and Kestra intrusions but not RAGFlow's, whose objective was narrower credential
   13    interception. Together they establish AI gateways, retrieval platforms and orchestration services
   14    as a distinct, high-value attack surface.
   15  discovered_at: "2026-08-31T05:25:00Z"
   16  updated_at: null
   17  event_date: "2026-08-26"
   18  run_id: 2026-08-31T0411Z-intel
   19  priority: high
   20  immediate_action: null
   21  tags: [cloud, vulnerabilities, actively-exploited, cryptocrime]
   22  regions: [global]
   23  sectors: [technology]
   24  entities: []
   25  techniques: [T1190, T1059.006, T1059.004, T1552.001, T1057, T1518, T1036.005, T1564.001, T1496, T1098.004, T1053.003, T1222.002, T1505, T1071.001, T1095, T1105]
   26  affected_products: ["BerriAI LiteLLM", "RAGFlow", "Kestra"]
   27  cves:
   28    - id: CVE-2026-42271
   29      cvss: "8.7"
   30      epss: null
   31      type: rce
   32      vector: zero-click
   33      auth: post-auth
   34      status: [cisa-kev, exploited, patch-available]
   35      affected: ">= 1.74.2, < 1.83.7"
   36      fixed: "1.83.7"
   37    - id: CVE-2026-48710
   38      cvss: "6.5"
   39      epss: null
   40      type: auth-bypass
   41      vector: zero-click
   42      auth: pre-auth
   43      status: [exploited, patch-available, cisa-kev]
   44      affected: "<= 1.0.0"
   45      fixed: "1.0.1"
   46    - id: CVE-2026-49869
   47      cvss: "10.0"
   48      epss: null
   49      type: auth-bypass
   50      vector: zero-click
   51      auth: pre-auth
   52      status: [exploited, patch-available, cisa-kev]
   53      affected: "prior to 1.0.45 and 1.3.21"
   54      fixed: "1.0.45 / 1.3.21"
   55  sources:
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 56-63
   64    - url: "https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr"
   65      publisher: "Starlette / Kludex (GitHub Security Advisory)"
   66      date: "2026-05-21"
   67      role: corroborating
        … 2 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 68-75
   76  closed_sources: []
   77  evidence:
        … 5 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 78-92
   93  verification: single-source
   94  sourcing_note: "First-party Microsoft telemetry from its own detection surface. Microsoft states high confidence in the LiteLLM and Kestra initial-access assessments, and explicitly low confidence in which vulnerability, if any, enabled the RAGFlow intrusion — that uncertainty is preserved in the body rather than resolved."
   95  confidence: high
   96  references: ["2026-06-09/cve-2026-42271-berriai-litellm-low-privilege-command-injecti", "2026-05-30/cve-2026-48710-badhost-starlette-fastapi-vllm-litellm-mcp-sd"]
   97  deep_dive: true
   98  deep_dive_category: cloud-saas
   99  org_triage: null
  100  classification:
  101    reliability: A
  102    credibility: 2
  103  watchlist_hit: false
  104  actions:
  105    - "Audit every internet-reachable LiteLLM, RAGFlow or Kestra deployment for direct exposure of admin/management interfaces; patch LiteLLM against CVE-2026-42271/CVE-2026-48710 and Kestra against CVE-2026-49869 immediately, and rotate every credential (model-provider keys, LiteLLM master key, database connection strings) that gateway process could have held, since a patch alone does not invalidate an already-exposed secret."
  106  updates:
  107  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2026-48710 and CVE-2026-49869 in its Known Exploited Vulnerabilities catalog, which the CVE statuses now record. A clause pointing at the store's earlier coverage was reworded to the disclosure date.
  116    - at: "2026-12-20T15:17:46Z"
  117      run_id: 2026-12-20T1406Z-audit
  118      type: correction
  119      summary: >
  120        Microsoft assesses that the LiteLLM intrusion likely began at the exposed gateway and names the
  121        CVE-2026-42271 and CVE-2026-48710 chain as the relevant public path, not the confirmed entry; the
  122        Starlette advisory was published on 2026-05-21, and in the Kestra case the remote script ran without
  123        being written as a standalone script file first, not without anything written to disk.
  124      fields: [body, sources, summary]
  125  migrated_from: null
  126  ---
  127  
  128  AI gateways, retrieval platforms and workflow orchestrators have become a new layer of enterprise infrastructure sitting between users, applications, data and models — and that position concentrates credentials, data access and execution privilege in one runtime. Microsoft Threat Intelligence confirms three separate real-world intrusions exploiting exactly that concentration: a LiteLLM gateway, a RAGFlow retrieval-augmented-generation deployment, and a Kestra workflow orchestration environment ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)). LiteLLM's half of the chain was disclosed in April 2026 ([BerriAI (GitHub Security Advisory), 2026-04-21](https://github.com/BerriAI/litellm/security/advisories/GHSA-v4p8-mg3p-g94g)); what is new here is confirmation that the chain reached real production environments, alongside two further distinct AI-workload intrusions with no vulnerability overlap.
  129  
  130  ## Case 1: LiteLLM gateway — credential harvesting to database exfiltration to cryptomining
  131  
  132  Microsoft assesses with high confidence that initial access likely occurred through exploitation of the exposed LiteLLM gateway surface, and names as the relevant public vulnerability path CVE-2026-42271 (CVSS 8.7, affecting LiteLLM >= 1.74.2 and < 1.83.7, fixed in 1.83.7 — [BerriAI GHSA-v4p8-mg3p-g94g](https://github.com/BerriAI/litellm/security/advisories/GHSA-v4p8-mg3p-g94g)), a command-execution flaw in LiteLLM's MCP stdio test endpoints, chained with CVE-2026-48710 (CVSS 6.5, affecting Starlette <= 1.0.0, fixed in 1.0.1 — [Starlette GHSA-86qp-5c8j-p5mr](https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr)), a host-header validation bypass that can strip the authentication requirement in vulnerable configurations, potentially making the command execution reachable without valid credentials. In the observed chain, which ran six stages ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)), the payload first read `/proc/1/environ`, filtering for provider API keys, the LiteLLM master key, database connection strings and other credential-shaped values, and exfiltrated them. Second, a masqueraded ELF binary was retrieved and launched with Linux-service-style arguments; a parallel shell-based delivery path provided redundancy. Third, the payload fingerprinted the host, checked for passwordless sudo, and swept for competing miners or remote-access tooling. Fourth, it loaded the Linux MSR kernel module with write access — RandomX/XMRig CPU-tuning behaviour — and rewrote crontab entries to remove rival miners before installing its own. Fifth, using the harvested `DATABASE_URL`, it connected directly to the LiteLLM-backed Azure Database for PostgreSQL instance and dumped the `LiteLLM_ProxyModelTable` and `LiteLLM_VerificationToken` tables — model configuration, upstream provider keys and proxy-issued virtual keys — base64-encoding and exfiltrating the output in chunks to an out-of-band endpoint. Sixth, it established durable access via an SSH key written to a service account, immutable-flag protection on its payload directories, and periodic callbacks confirming continued execution.
  133  
  134  ## Case 2: RAGFlow — a persistent hook inside the application itself
  135  
  136  Microsoft assesses with high confidence that initial access to RAGFlow likely began with exploitation of the exposed application surface, but has only low confidence in which specific vulnerability, if any, enabled the resulting code execution ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)). What followed exploitation was distinctive: the payload located the RAGFlow install from inside the container, identified the tenant LLM configuration code path, and modified the application's own startup/import sequence so a hidden hook would load every time the service started — persistence implemented as a backdoored application component rather than a separate process, surviving container restarts as long as the modified filesystem state remains. The hook then wrapped the tenant LLM configuration flow itself, capturing provider type, model name, API key material and endpoint metadata every time a user configured a new LLM connection from that point forward, and exfiltrated it over outbound HTTP with errors suppressed so the application kept functioning normally.
  137  
  138  ## Case 3: Kestra — workflow execution as the shell-access primitive
  139  
  140  Microsoft assesses with high confidence that the Kestra intrusion likely began with exploitation of CVE-2026-49869 (CVSS 10.0 Critical, affecting Kestra prior to 1.0.45 and 1.3.21, fixed in those releases — [Kestra GHSA-5vc5-wxxq-3fjx via the CVE Program](https://vulnerability.circl.lu/vuln/CVE-2026-49869)), a pre-authentication bypass that lets an unauthenticated, network-reachable attacker skip the login mechanism entirely, define a malicious workflow using Kestra's Process runner, and trigger shell-script execution on a worker node. Because the worker had access to the mounted Docker socket, the attacker queried container metadata and enumerated the `Config.Env` arrays of every other container reachable through that socket — a single compromised orchestration worker exposing the environment-embedded cloud keys, database passwords and API tokens of unrelated containers on the same host. A cryptominer (XMRig, RandomX-tuned) was then deployed, and a later workflow-origin event retrieved and executed a remote script via a curl-pipe-shell pattern without writing it as a standalone script file first, storing its output through Kestra's own key-value interface.
  141  
  142  ## The pattern that matters more than any single product
  143  
  144  Initial access differed — command execution from a gateway process, SSRF-then-RCE against a web application, and workflow-engine authentication bypass — but credential collection and durable access converged in all three; resource monetisation converged in two of the three (LiteLLM's cryptomining, Kestra's XMRig deployment on the compromised worker), while the RAGFlow intrusion pursued only future-credential interception with no miner or interactive shell observed ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)). Microsoft's own framing is the operational takeaway: these platforms should be monitored according to their control-plane role, not as isolated applications, because a gateway, retrieval or orchestration service can concentrate credentials, database access, workflow execution and container privileges in one runtime. Correlating an unexpected shell or interpreter spawned from an AI-workload process with subsequent secret access, application-file modification, Docker-socket use, outbound callbacks and resource-hijacking activity exposes this class of attack earlier than any single product-specific indicator ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)).
  145  
  146  **Defender takeaway:** treat internet-reachable AI gateways, retrieval platforms and orchestrators as Tier-0 secrets stores, not as ordinary applications. Require authentication on every API and UI surface, never expose management interfaces directly to the internet, issue scoped per-team virtual keys rather than sharing master keys, and store upstream provider credentials in a managed secret store rather than process environment variables. Restrict database access for the gateway's service account to the minimum required objects, and mount container temporary directories non-executable where feasible. Detection concepts: any AI-gateway, retrieval or orchestration process spawning a shell, downloader or scripting interpreter is the earliest high-value pivot — this is not expected behaviour for normal model-routing, retrieval or workflow-scheduling activity; command-line references to `/proc/1/environ`, `DATABASE_URL` or PostgreSQL client libraries appearing anywhere in that process's descendant commands are a strong secondary signal; and unfamiliar Docker-socket access from an orchestration worker, or configuration files inside an AI application's own source tree changing outside a deployment window, both warrant investigation. **Triage:** administrative maintenance of these platforms is itself process-heavy and can resemble the early stages of this pattern; the discriminator is process ancestry combined with destination — a gateway process's child shell reaching outbound to raw-IP infrastructure or an out-of-band callback domain, rather than to the model-provider or database endpoints the platform is configured to reach, separates compromise from routine operation.
  147  
  148  ## Correction — 2026-12-20T15:17:46Z
  149  
  150  Microsoft assesses with high confidence that initial access to the LiteLLM gateway likely occurred through exploitation of its exposed surface and names CVE-2026-42271, chained with CVE-2026-48710, as the relevant public vulnerability path; it does not state the chain as the confirmed entry ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)). The Starlette advisory was published on 2026-05-21 ([Starlette GHSA-86qp-5c8j-p5mr](https://github.com/Kludex/starlette/security/advisories/GHSA-86qp-5c8j-p5mr)). In the Kestra case Microsoft says the remote script ran without being written as a standalone script file first, not that nothing was written to disk.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -8 +8 @@ summary: >
  infrastructure: a LiteLLM gateway {+likely+} compromised [-via-]{+through its exposed surface, with+} CVE-2026-42271 chained with [-CVE-2026-48710,-]{+CVE-2026-48710 as the relevant public path,+} a
@@ -10 +10 @@ summary: >
  environment {+likely+} exploited via CVE-2026-49869. Credential harvesting and durable persistence recurred
@@ -66 +66 @@ sources:
    date: [-"2026-05-30"-]{+"2026-05-21"+}
@@ -115,0 +116,9 @@ updates:
  {+- at: "2026-12-20T15:17:46Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Microsoft assesses that the LiteLLM intrusion likely began at the exposed gateway and names the+}
{+      CVE-2026-42271 and CVE-2026-48710 chain as the relevant public path, not the confirmed entry; the+}
{+      Starlette advisory was published on 2026-05-21, and in the Kestra case the remote script ran without+}
{+      being written as a standalone script file first, not without anything written to disk.+}
{+    fields: [body, sources, summary]+}
@@ -119 +128 @@ migrated_from: null
… gateway, a RAGFlow retrieval-augmented-generation deployment, and a Kestra workflow orchestration [-environment. The initial-access paths differed by product, and credential theft and durable persistence recur across all three, but resource monetisation was specific to two of them: Microsoft states the LiteLLM and Kestra objectives each included compute monetisation, while the RAGFlow intrusion's objective was narrower — intercepting newly configured LLM provider credentials and model metadata, with no miner deployment observed-]{+environment+} ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)). LiteLLM's half of the chain was …
@@ -123 +132 @@ AI gateways, retrieval platforms and workflow orchestrators have become a new la
Microsoft assesses with high confidence that initial access [-exploited-]{+likely occurred through exploitation of+} the exposed LiteLLM gateway [-surface via-]{+surface, and names as the relevant public vulnerability path+} CVE-2026-42271 (CVSS 8.7, affecting LiteLLM >= 1.74.2 and < 1.83.7, … validation bypass that can strip the authentication requirement in vulnerable [-configurations —-]{+configurations, potentially making+} the [-combination yields unauthenticated remote code-]{+command+} execution [-in the gateway process itself. From that foothold,-]{+reachable without valid credentials. In+} the observed [-chain-]{+chain, which+} ran six [-stages. First,-]{+stages ([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)),+} the payload {+first+} read [-`/proc/1/environ` — the environment block of the gateway's PID-1 process in its container —-]{+`/proc/1/environ`,+} filtering for provider API keys, the LiteLLM master key, database connection strings and other credential-shaped values, and exfiltrated [-them using whichever of Python's `urllib`, `curl` or `wget` was available.-]{+them.+} Second, a masqueraded ELF binary was retrieved and launched with …
@@ -127 +136 @@ Microsoft assesses with high confidence that initial access exploited the expose
Microsoft assesses with high confidence that [-the-]{+initial access to+} RAGFlow [-intrusion also-]{+likely+} began with exploitation of the exposed application surface, but[-states explicitly it-] has only low confidence in which specific [-vulnerability-]{+vulnerability, if any,+} enabled the resulting code execution [-— telemetry could not isolate the precise execution sink from inside the RAGFlow Flask service process. Several publicly documented RAGFlow vulnerabilities provide plausible technical context without being confirmed as the cause.-]{+([Microsoft Threat Intelligence, 2026-08-26](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/)).+} What followed exploitation was distinctive: the payload located the RAGFlow … HTTP with errors suppressed so the application kept functioning normally.[-Unlike the LiteLLM case, Microsoft observed no miner deployment or interactive shell here — the objective was narrowly future-credential interception.-]
@@ -131 +140 @@ Microsoft assesses with high confidence that the RAGFlow intrusion also began wi
Microsoft assesses with high confidence that the Kestra intrusion [-exploited-]{+likely began with exploitation of+} CVE-2026-49869 (CVSS 10.0 Critical, affecting Kestra prior to 1.0.45 and … Process runner, and trigger shell-script execution on a worker node.[-Two closely timed workflow-origin shell sessions followed: the first performed shell initialisation, the second executed the main follow-on actions.-] Because the worker had access to the mounted Docker socket, … retrieved and executed a remote script via a curl-pipe-shell pattern [-with no-]{+without writing it as a standalone script+} file [-ever written to disk,-]{+first,+} storing its output through Kestra's own key-value [-interface rather than a standalone file.-]{+interface.+}
@@ -137,0 +147,4 @@ Initial access differed — command execution from a gateway process, SSRF-then-

{+## Correction — 2026-12-20T15:17:46Z+}

{+Microsoft assesses with high confidence that initial access to the LiteLLM gateway … (81 words, whole in the current state above) … a standalone script file first, not that nothing was written to disk.+}

# review entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 4/4, updates 2/3, sections 2/3 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-86206 / CVE-2026-86207 / CVE-2026-86218 — N-able N-central: a third, unrelated auth-bypass/RCE chain in five weeks, the third CVE a pre-auth CVSS 10.0 zero-day N-able says is already exploited"
    5  headline: "N-able ships a fourth emergency hotfix in five weeks after Huntress found a fully patched N-central server compromised"
    6  summary: >
    7    N-able's N-central RMM platform has shipped four emergency hotfixes against three separate,
    8    unrelated authentication/RCE flaw sets since 1 August 2026. Huntress began investigating on 2026-09-04 after a
    9    customer's fully patched N-central server was compromised; N-able's Hotfix 3
   10    (CVE-2026-86206, CVE-2026-86207) followed on 2026-09-05, and a third, independent researcher then
   11    reported CVE-2026-86218 — a pre-auth CVSS 10.0 remote-code-execution zero-day N-able's own Active
   12    Incident dashboard states has been observed exploited in the wild. Hotfix 4 (build 2026.3.1.14) is
   13    mandatory even for servers already on Hotfix 3.
   14  discovered_at: "2026-09-07T04:33:00Z"
   15  updated_at: null
   16  event_date: "2026-09-06"
   17  run_id: 2026-09-07T0411Z-intel
   18  priority: critical
   19  immediate_action:
   20    title: "Upgrade every self-hosted N-central server to 2026.3 Hotfix 4 (build 2026.3.1.14) now"
   21    action: >
   22      N-able says CVE-2026-86218, a pre-authentication remote code execution flaw rated CVSS 10.0, has been
   23      exploited in the wild. Apply Hotfix 4 (build 2026.3.1.14) to every self-hosted N-central server now, even one
   24      already on Hotfix 3, restrict its console to a VPN or IP allowlist, and audit user and role tables for accounts
   25      nobody authorised.
   26  tags:
   27    - vulnerabilities
   28    - actively-exploited
   29    - auth-bypass
   30    - pre-auth
   31    - rce
   32    - zero-day
   33    - supply-chain
   34    - identity
   35    - patch-available
   36  regions:
   37    - global
   38    - europe
   39  sectors:
   40    - technology
   41    - public-sector
   42  entities:
   43    - "product:n-able-n-central"
   44  techniques:
   45    - T1190
   46    - T1136.001
   47    - T1219
   48    - T1572
   49  affected_products:
   50    - "N-able N-central"
   51  cves:
   52    - id: CVE-2026-86206
   53      cvss: "6.9"
   54      epss: "0.00287"
   55      type: auth-bypass
   56      vector: zero-click
   57      auth: pre-auth
   58      status: [patch-available]
   59      affected: "< 2026.3 HF3 (2026.3.1.13)"
   60      fixed: "2026.3.1.13 (HF3) / 2026.4"
   61    - id: CVE-2026-86207
   62      cvss: "7.7"
   63      epss: "0.00296"
   64      type: auth-bypass
   65      vector: zero-click
   66      auth: post-auth
   67      status: [patch-available]
   68      affected: "< 2026.3 HF3 (2026.3.1.13)"
   69      fixed: "2026.3.1.13 (HF3)"
   70    - id: CVE-2026-86218
   71      cvss: "10.0"
   72      epss: "0.00411"
   73      type: rce
   74      vector: zero-click
   75      auth: pre-auth
   76      status: [exploited, patch-available, cisa-kev]
   77      affected: "< 2026.3 HF4 (2026.3.1.14), including servers already on HF3"
   78      fixed: "2026.3.1.14 (HF4)"
   79  sources:
        … 6 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 80-103
  104  closed_sources: []
  105  evidence:
        … 4 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 106-113
  114  verification: multi-source
  115  sourcing_note: >
  116    N-able's Active Incident dashboard and its Jason Murphy say CVE-2026-86218 has been observed
  117    exploited in the wild, while the Hotfix 4 release notes published alongside state no confirmed production
  118    exploitation. The scores of CVE-2026-86206 (6.9) and CVE-2026-86207 (7.7, low privileges required)
  119    come from the CNA record N-able assigned, because N-able's own hotfix post names the fixes but not
  120    the scores.
  121  confidence: high
  122  references:
  123    - "2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited"
  124  deep_dive: true
  125  deep_dive_category: identity-infra
  126  org_triage: null
  127  classification:
  128    reliability: B
  129    credibility: 2
  130  watchlist_hit: false
  131  actions:
  132    - "Upgrade every self-hosted N-central server to 2026.3 Hotfix 4 (build 2026.3.1.14) now, even if already on Hotfix 3 — HF3 does not close CVE-2026-86218 — and restrict the console to a VPN or IP allowlist."
  133    - "Audit N-central user/role tables for accounts created without authorization, watching in particular for email addresses appended with an unexpected string such as \".invalid\"."
  134  updates:
  135  … 2026-12-13T14:33:23Z correction: OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept and a public Nuclei detection template, where the analysis said no cited source described a public proof of concept. N-able calls the third flaw unrelated to the previously disclosed CVEs, and Huntress calls the second chain completely distinct from the August flaws; the analysis had attributed both statements to N-able. CISA added CVE-2026-86218 to its Known Exploited Vulnerabilities catalogue on 2026-09-08.
  146  … 2026-12-20T15:34:08Z correction: Huntress cannot confirm which exploit the attacker used on the fully patched server and does not say it had been compromised before; no cited page names the actor or ransomware behind the August chain; N-able's Hotfix 4 notice says that release supersedes Hotfix 3. Huntress says an attacker controlling N-central can push scripts and jobs to many or all managed endpoints.
  155    - at: "2026-12-27T15:05:03Z"
  156      run_id: 2026-12-27T1406Z-audit
  157      type: correction
  158      summary: >
  159        The statement that the exploit chain gives full administrative control over user management belongs
  160        to the earlier chain, CVE-2026-86206 and CVE-2026-86207, not to CVE-2026-86218, for which the urgent
  161        action first gave it.
  162      fields: [body, immediate_action]
  163  migrated_from: null
  164  ---
  165  
  166  N-able's N-central — the remote-monitoring-and-management (RMM) platform MSPs use to centrally patch, monitor and remotely access their customers' servers and endpoints — has now shipped four emergency hotfixes in five weeks against three separate, mechanically unrelated flaw sets. The first, disclosed 1–2 August 2026 (CVE-2026-18556 / CVE-2026-18577), is a separate flaw pair. What follows concerns the second and third flaw sets: Huntress calls the second chain completely distinct from the flaws N-able's August hotfixes addressed, and N-able calls the third unrelated to the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).
  167  
  168  Huntress's investigation of the second chain began on 4 September 2026, after a customer's fully patched N-central production server was compromised ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Huntress reproduced and validated a working proof-of-concept authentication bypass against N-central 2026.3.1.10 and shared it with N-able, which shipped Hotfix 3 (build 2026.3.1.13) fixing two newly designated flaws ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation); [N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)): CVE-2026-86206, an access-control gap in N-central's internal API filter granting unauthorized access to internal-only APIs ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)), and CVE-2026-86207 (CVSS 7.7), an authentication bypass by primary weakness reaching the same internal APIs ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86207-cwe-305-authentication-bypass-by-primary-weakness-in-n-able-n-central-fdc4e7f222848fbd)). Huntress states this "net new exploit chain… potentially leverages one or both" of the two CVEs, but because logs on the compromised appliance had already rotated by the time of investigation, it cannot confirm which specific flaw the attacker used, nor rule out a third path.
  169  
  170  On 2026-09-06 N-able published Hotfix 4 for CVE-2026-86218 ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)), which N-able's Jason Murphy, in a message Huntress quotes, calls a critical zero-day that a third, independent researcher reported, unrelated to the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). CVE-2026-86218 is a pre-authentication remote-code-execution flaw (CWE-96, static code injection) rated CVSS 10.0 — the maximum possible score ([OffSeq Threat Radar, 2026-09-06](https://radar.offseq.com/threat/cve-2026-86218-cwe-96-improper-neutralization-of-directives-in-statically-saved-code-static-code-70cdd1c30c8772ef)). Huntress reports that both N-able's own Active Incident dashboard and N-able's Jason Murphy convey that this flaw has been exploited in the wild ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)) — Murphy's own quoted words state "Since the disclosures, a third, independent researcher alerted us to a new vulnerability that has been exploited in the wild"; Murphy separately confirmed on record that "this one is a Zero day." N-able's concurrently published Hotfix 4 release notes carry a narrower, conflicting statement — "we have no confirmations that this vulnerability has been exploited in production environments, but unpatched systems remain at risk" ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)) — leaving the vendor's own account internally inconsistent on confirmed exploitation while agreeing the flaw is a live zero-day. Hotfix 4 (build 2026.3.1.14) supersedes Hotfix 3 and is mandatory even for servers already running it; N-able-hosted (NCOD) instances were already remediated automatically.
  171  
  172  Across both the August and September chains, successful exploitation grants an attacker full administrative control over N-central's user and role management — the same privilege level normally reserved for trusted NOC and engineering staff ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). From there, an attacker can create rogue administrator accounts, push arbitrary scripts and jobs to many or all managed endpoints, and pivot into managed customer networks via N-central's built-in Take Control remote-access feature or by registering a persistent tunnel service ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Because N-central sits between an MSP and every customer network it manages, a single compromised instance is a force multiplier reaching every downstream client — a class of exposure directly relevant to any Swiss cantonal or communal administration that outsources IT operations to an MSP running this platform.
  173  
  174  Huntress's detection guidance differs from the August incident: rather than the Take Control feature, this activity targets the underlying API and appliance logs directly. Defenders should review N-central's `envoy_proxy_HTTPS.log` and `syslog ncentraldms` for URL-encoded internal-API-route access anomalies, and audit newly created user accounts for unusual naming conventions — Huntress specifically flags email addresses suffixed with `.invalid` or similar string manipulations designed to pass casual inspection ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Reconnaissance for the September chain also probed the `remoteControlAction.do?method=getPierDetails` endpoint with specific appliance IDs to map the environment before exploitation. Huntress shared its reproduction directly with N-able ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)), and OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)).
  175  
  176  **Triage:** legitimate N-central administration routinely creates new users and pushes jobs across the managed fleet, so neither activity alone is a signal. For the September chain, the discriminator Huntress's own investigation supports is a newly created or role-elevated account whose creation coincides with anomalous internal-API access or unusual entries in the appliance's own logs. Huntress's discriminator for the separate August chain — a remote-control session from a support-style account (e.g. the default "MSP Support" identity) that targets a domain controller or other high-value host outside an expected support ticket or maintenance window — remains a valid signal for that earlier flaw set but is not the pattern Huntress observed for September's API/log-based activity.
  177  
  178  **Defender takeaway:** treat every self-hosted N-central instance as a high-value target regardless of prior patch level — a fully patched server was compromised through a chain Huntress ties, without confirming it, to flaws fixed only after the compromise. Patch to Hotfix 4 now, restrict console exposure to a VPN or allowlist, enforce MFA on every N-central account, and audit for anomalous account creation and job/script pushes rather than relying on any single indicator.
  179  
  180  ## Correction — 2026-12-13T14:33:23Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 76 words, lines 180-183
  184  ## Correction — 2026-12-20T15:34:08Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 90 words, lines 184-187
  188  ## Correction — 2026-12-27T15:05:03Z
  189  
  190  The statement that the exploit chain gives full administrative control over user management belongs to the earlier chain, CVE-2026-86206 and CVE-2026-86207, not to CVE-2026-86218, for which the urgent action first gave it ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). The account audit stays necessary, because a server may have been attacked through that chain before Hotfix 4.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -22,8 +22,4 @@ immediate_action:
    [-N-able's own Active Incident dashboard and N-able's Jason Murphy both state CVE-2026-86218 —-]{+N-able says CVE-2026-86218,+} a pre-authentication [-remote-code-execution-]{+remote code execution+} flaw rated CVSS [-10.0 —-]{+10.0,+} has been[-observed-]
    exploited in the [-wild, even though the concurrently published-]{+wild. Apply+} Hotfix 4 [-release notes hedge-]{+(build 2026.3.1.14)+} to [-no confirmed-]
[-    production exploitation. Hotfix 4 supersedes Hotfix 3 and is required-]{+every self-hosted N-central server now,+} even [-for servers-]{+one+}
    already [-upgraded to it; hosted (NCOD) instances are already patched by N-able. Self-hosted-]
[-    administrators must apply-]{+on+} Hotfix [-4 immediately,-]{+3,+} restrict [-the N-central-]{+its+} console to a VPN or IP allowlist, and audit [-user/role-]{+user and role+} tables for accounts
    [-created without authorization — the exploit-]
[-    chain grants full administrative control over user management.-]{+nobody authorised.+}
@@ -158,0 +155,8 @@ updates:
  {+- at: "2026-12-27T15:05:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      The statement that the exploit chain gives full administrative control over user management belongs+}
{+      to the earlier chain, CVE-2026-86206 and CVE-2026-86207, not to CVE-2026-86218, for which the urgent+}
{+      action first gave it.+}
{+    fields: [body, immediate_action]+}
@@ -162 +166 @@ migrated_from: null
… The first, disclosed 1–2 August 2026 (CVE-2026-18556 / CVE-2026-18577), is [-covered separately.-]{+a separate flaw pair.+} What follows concerns the second and third flaw sets: Huntress …
@@ -182,0 +187,4 @@ Huntress says it cannot confirm which exploit the attacker used on the fully pat

{+## Correction — 2026-12-27T15:05:03Z+}

{+The statement that the exploit chain gives full administrative control over user … (52 words, whole in the current state above) … a server may have been attacked through that chain before Hotfix 4.+}

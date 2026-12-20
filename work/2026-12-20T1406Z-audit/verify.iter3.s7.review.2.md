# review entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 6/6, evidence 4/4, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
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
   22      N-able's own Active Incident dashboard and N-able's Jason Murphy both state CVE-2026-86218 — a
   23      pre-authentication remote-code-execution flaw rated CVSS 10.0 — has been observed exploited in
   24      the wild, even though the concurrently published Hotfix 4 release notes hedge to no confirmed
   25      production exploitation. Hotfix 4 supersedes Hotfix 3 and is required even for servers already
   26      upgraded to it; hosted (NCOD) instances are already patched by N-able. Self-hosted
   27      administrators must apply Hotfix 4 immediately, restrict the N-central console to a VPN or IP
   28      allowlist, and audit user/role tables for accounts created without authorization — the exploit
   29      chain grants full administrative control over user management.
   30  tags:
   31    - vulnerabilities
   32    - actively-exploited
   33    - auth-bypass
   34    - pre-auth
   35    - rce
   36    - zero-day
   37    - supply-chain
   38    - identity
   39    - patch-available
   40  regions:
   41    - global
   42    - europe
   43  sectors:
   44    - technology
   45    - public-sector
   46  entities:
   47    - "product:n-able-n-central"
   48  techniques:
   49    - T1190
   50    - T1136.001
   51    - T1219
   52    - T1572
   53  affected_products:
   54    - "N-able N-central"
   55  cves:
   56    - id: CVE-2026-86206
   57      cvss: "6.9"
   58      epss: "0.00287"
   59      type: auth-bypass
   60      vector: zero-click
   61      auth: pre-auth
   62      status: [patch-available]
   63      affected: "< 2026.3 HF3 (2026.3.1.13)"
   64      fixed: "2026.3.1.13 (HF3) / 2026.4"
   65    - id: CVE-2026-86207
   66      cvss: "7.7"
   67      epss: "0.00296"
   68      type: auth-bypass
   69      vector: zero-click
   70      auth: post-auth
   71      status: [patch-available]
   72      affected: "< 2026.3 HF3 (2026.3.1.13)"
   73      fixed: "2026.3.1.13 (HF3)"
   74    - id: CVE-2026-86218
   75      cvss: "10.0"
   76      epss: "0.00411"
   77      type: rce
   78      vector: zero-click
   79      auth: pre-auth
   80      status: [exploited, patch-available, cisa-kev]
   81      affected: "< 2026.3 HF4 (2026.3.1.14), including servers already on HF3"
   82      fixed: "2026.3.1.14 (HF4)"
   83  sources:
        … 6 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 84-107
  108  closed_sources: []
  109  evidence:
        … 4 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 110-117
  118  verification: multi-source
  119  sourcing_note: >
  120    N-able's Active Incident dashboard and its Jason Murphy say CVE-2026-86218 has been observed
  121    exploited in the wild, while the Hotfix 4 release notes published alongside state no confirmed production
  122    exploitation. The scores of CVE-2026-86206 (6.9) and CVE-2026-86207 (7.7, low privileges required)
  123    come from the CNA record N-able assigned, because N-able's own hotfix post names the fixes but not
  124    the scores.
  125  confidence: high
  126  references:
  127    - "2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited"
  128  deep_dive: true
  129  deep_dive_category: identity-infra
  130  org_triage: null
  131  classification:
  132    reliability: B
  133    credibility: 2
  134  watchlist_hit: false
  135  actions:
  136    - "Upgrade every self-hosted N-central server to 2026.3 Hotfix 4 (build 2026.3.1.14) now, even if already on Hotfix 3 — HF3 does not close CVE-2026-86218 — and restrict the console to a VPN or IP allowlist."
  137    - "Audit N-central user/role tables for accounts created without authorization, watching in particular for email addresses appended with an unexpected string such as \".invalid\"."
  138  updates:
  139  … 2026-12-13T14:33:23Z correction: OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept and a public Nuclei detection template, where the analysis said no cited source described a public proof of concept. N-able calls the third flaw unrelated to the previously disclosed CVEs, and Huntress calls the second chain completely distinct from the August flaws; the analysis had attributed both statements to N-able. CISA added CVE-2026-86218 to its Known Exploited Vulnerabilities catalogue on 2026-09-08.
  150    - at: "2026-12-20T15:34:08Z"
  151      run_id: 2026-12-20T1406Z-audit
  152      type: correction
  153      summary: >
  154        Huntress cannot confirm which exploit the attacker used on the fully patched server and does not say
  155        it had been compromised before; no cited page names the actor or ransomware behind the August chain;
  156        N-able's Hotfix 3 status page is no longer published, and its Hotfix 4 notice says that release
  157        supersedes Hotfix 3. Huntress says an attacker controlling N-central can push scripts and jobs to
  158        many or all managed endpoints.
  159      fields: [body, headline, sources, summary]
  160  migrated_from: null
  161  ---
  162  
  163  N-able's N-central — the remote-monitoring-and-management (RMM) platform MSPs use to centrally patch, monitor and remotely access their customers' servers and endpoints — has now shipped four emergency hotfixes in five weeks against three separate, mechanically unrelated flaw sets. The first, disclosed 1–2 August 2026 (CVE-2026-18556 / CVE-2026-18577), is covered separately. What follows concerns the second and third flaw sets: Huntress calls the second chain completely distinct from the flaws N-able's August hotfixes addressed, and N-able calls the third unrelated to the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).
  164  
  165  Huntress's investigation of the second chain began on 4 September 2026, after a customer's fully patched N-central production server was compromised ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Huntress reproduced and validated a working proof-of-concept authentication bypass against N-central 2026.3.1.10 and shared it with N-able, which shipped Hotfix 3 (build 2026.3.1.13) fixing two newly designated flaws ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation); [N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)): CVE-2026-86206, an access-control gap in N-central's internal API filter granting unauthorized access to internal-only APIs ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)), and CVE-2026-86207 (CVSS 7.7), an authentication bypass by primary weakness reaching the same internal APIs ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86207-cwe-305-authentication-bypass-by-primary-weakness-in-n-able-n-central-fdc4e7f222848fbd)). Huntress states this "net new exploit chain… potentially leverages one or both" of the two CVEs, but because logs on the compromised appliance had already rotated by the time of investigation, it cannot confirm which specific flaw the attacker used, nor rule out a third path.
  166  
  167  On 2026-09-06 N-able published Hotfix 4 for CVE-2026-86218 ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)), which N-able's Jason Murphy, in a message Huntress quotes, calls a critical zero-day that a third, independent researcher reported, unrelated to the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). CVE-2026-86218 is a pre-authentication remote-code-execution flaw (CWE-96, static code injection) rated CVSS 10.0 — the maximum possible score ([OffSeq Threat Radar, 2026-09-06](https://radar.offseq.com/threat/cve-2026-86218-cwe-96-improper-neutralization-of-directives-in-statically-saved-code-static-code-70cdd1c30c8772ef)). Huntress reports that both N-able's own Active Incident dashboard and N-able's Jason Murphy convey that this flaw has been exploited in the wild ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)) — Murphy's own quoted words state "Since the disclosures, a third, independent researcher alerted us to a new vulnerability that has been exploited in the wild"; Murphy separately confirmed on record that "this one is a Zero day." N-able's concurrently published Hotfix 4 release notes carry a narrower, conflicting statement — "we have no confirmations that this vulnerability has been exploited in production environments, but unpatched systems remain at risk" ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)) — leaving the vendor's own account internally inconsistent on confirmed exploitation while agreeing the flaw is a live zero-day. Hotfix 4 (build 2026.3.1.14) supersedes Hotfix 3 and is mandatory even for servers already running it; N-able-hosted (NCOD) instances were already remediated automatically.
  168  
  169  Across both the August and September chains, successful exploitation grants an attacker full administrative control over N-central's user and role management — the same privilege level normally reserved for trusted NOC and engineering staff ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). From there, an attacker can create rogue administrator accounts, push arbitrary scripts and jobs to many or all managed endpoints, and pivot into managed customer networks via N-central's built-in Take Control remote-access feature or by registering a persistent tunnel service ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Because N-central sits between an MSP and every customer network it manages, a single compromised instance is a force multiplier reaching every downstream client — a class of exposure directly relevant to any Swiss cantonal or communal administration that outsources IT operations to an MSP running this platform.
  170  
  171  Huntress's detection guidance differs from the August incident: rather than the Take Control feature, this activity targets the underlying API and appliance logs directly. Defenders should review N-central's `envoy_proxy_HTTPS.log` and `syslog ncentraldms` for URL-encoded internal-API-route access anomalies, and audit newly created user accounts for unusual naming conventions — Huntress specifically flags email addresses suffixed with `.invalid` or similar string manipulations designed to pass casual inspection ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Reconnaissance for the September chain also probed the `remoteControlAction.do?method=getPierDetails` endpoint with specific appliance IDs to map the environment before exploitation. Huntress shared its reproduction directly with N-able ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)), and OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)).
  172  
  173  **Triage:** legitimate N-central administration routinely creates new users and pushes jobs across the managed fleet, so neither activity alone is a signal. For the September chain, the discriminator Huntress's own investigation supports is a newly created or role-elevated account whose creation coincides with anomalous internal-API access or unusual entries in the appliance's own logs. Huntress's discriminator for the separate August chain — a remote-control session from a support-style account (e.g. the default "MSP Support" identity) that targets a domain controller or other high-value host outside an expected support ticket or maintenance window — remains a valid signal for that earlier flaw set but is not the pattern Huntress observed for September's API/log-based activity.
  174  
  175  **Defender takeaway:** treat every self-hosted N-central instance as a high-value target regardless of prior patch level — a fully patched server was compromised through a chain Huntress ties, without confirming it, to flaws fixed only after the compromise. Patch to Hotfix 4 now, restrict console exposure to a VPN or allowlist, enforce MFA on every N-central account, and audit for anomalous account creation and job/script pushes rather than relying on any single indicator.
  176  
  177  ## Correction — 2026-12-13T14:33:23Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 86 words, lines 177-180
  181  ## Correction — 2026-12-20T15:34:08Z
  182  
  183  Huntress says it cannot confirm which exploit the attacker used on the fully patched server, nor rule out other flaws, and describes the chain as one that potentially uses one or both of CVE-2026-86206 and CVE-2026-86207; it does not say the server had been compromised before ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). No cited page names the actor or ransomware behind the August chain. N-able's Hotfix 3 status page is no longer published; its Hotfix 4 notice says the release supersedes Hotfix 3, build 2026.3.1.13 ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)). Huntress says an attacker with control of N-central can push new scripts and jobs to many or all managed endpoints ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -5 +5 @@ title: "CVE-2026-86206 / CVE-2026-86207 / CVE-2026-86218 — N-able N-central: a
headline: "N-able ships a fourth emergency hotfix in [-a month-]{+five weeks+} after {+Huntress found+} a fully patched N-central server [-was compromised again through a brand-new flaw"-]{+compromised"+}
@@ -8,2 +8,2 @@ summary: >
  unrelated authentication/RCE flaw sets since 1 August 2026. Huntress [-found-]{+began investigating+} on 2026-09-04 [-that-]{+after+} a
  customer's [-already-patched-]{+fully patched+} N-central server was [-compromised again;-]{+compromised;+} N-able's Hotfix 3
@@ -92,4 +91,0 @@ sources:
[-  - url: "https://status.n-able.com/2026/09/05/n-central-2026-3-hotfix-3-cve-2026-86206-and-cve-2026-86207/"-]
[-    publisher: "N-able Status (vendor)"-]
[-    date: "2026-09-05"-]
[-    role: primary-]
@@ -153,0 +150,10 @@ updates:
  {+- at: "2026-12-20T15:34:08Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Huntress cannot confirm which exploit the attacker used on the fully patched server and does not say+}
{+      it had been compromised before; no cited page names the actor or ransomware behind the August chain;+}
{+      N-able's Hotfix 3 status page is no longer published, and its Hotfix 4 notice says that release+}
{+      supersedes Hotfix 3. Huntress says an attacker controlling N-central can push scripts and jobs to+}
{+      many or all managed endpoints.+}
{+    fields: [body, headline, sources, summary]+}
@@ -157 +163 @@ migrated_from: null
… sets. The first, disclosed 1–2 August 2026 (CVE-2026-18556 / CVE-2026-18577), [-remains the one confirmed to have been exploited by the Storm-1175 ransomware actor with its StormEncryptor payload ([Huntress, 2026-08-03](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).-]{+is covered separately.+} What follows concerns the second and third flaw sets: Huntress …
@@ -159 +165 @@ N-able's N-central — the remote-monitoring-and-management (RMM) platform MSPs
… after a customer's fully patched N-central production server was compromised[-again-] ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Huntress reproduced and validated a working proof-of-concept authentication … and shared it with N-able, which shipped Hotfix 3 (build [-2026.3.1.13, 2026-09-05)-]{+2026.3.1.13)+} fixing two newly designated flaws [-([N-able-]{+([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation); [N-able+} Status, [-2026-09-05](https://status.n-able.com/2026/09/05/n-central-2026-3-hotfix-3-cve-2026-86206-and-cve-2026-86207/)):-]{+2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)):+} CVE-2026-86206, an access-control gap in N-central's internal API filter granting …
@@ -161 +167 @@ Huntress's investigation of the second chain began on 4 September 2026, after a
[-Hours after-]{+On 2026-09-06 N-able published+} Hotfix [-3 shipped,-]{+4 for CVE-2026-86218 ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)), which N-able's Jason Murphy,+} in[-the early morning of 6 September 2026,-] a [-third and-]{+message Huntress quotes, calls a critical zero-day that a third,+} independent researcher [-alerted N-able-]{+reported, unrelated+} to [-a wholly separate zero-day: CVE-2026-86218,-]{+the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). CVE-2026-86218 is+} a pre-authentication remote-code-execution flaw (CWE-96, static code injection) rated CVSS …
@@ -163 +169 @@ Hours after Hotfix 3 shipped, in the early morning of 6 September 2026, a third
… create rogue administrator accounts, push arbitrary scripts and jobs to [-every-]{+many or all+} managed [-endpoint,-]{+endpoints,+} and pivot into managed customer networks via N-central's built-in Take …
@@ -169 +175 @@ Huntress's detection guidance differs from the August incident: rather than the
… prior patch level — a fully patched server was compromised[-again-] through a [-completely distinct flaw class within a month of-]{+chain Huntress ties, without confirming it, to flaws fixed only after+} the [-last emergency fix.-]{+compromise.+} Patch to Hotfix 4 now, restrict console exposure to a …
@@ -173,0 +180,4 @@ OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of c

{+## Correction — 2026-12-20T15:34:08Z+}

{+Huntress says it cannot confirm which exploit the attacker used on the … (106 words, whole in the current state above) … new scripts and jobs to many or all managed endpoints ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).+}

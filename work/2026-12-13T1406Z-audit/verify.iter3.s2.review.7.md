# review entries/2026-09-07/cve-2026-86206-86207-86218-n-able-n-central-third-chain.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 6/7, evidence 4/4, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-86206 / CVE-2026-86207 / CVE-2026-86218 — N-able N-central: a third, unrelated auth-bypass/RCE chain in five weeks, the third CVE a pre-auth CVSS 10.0 zero-day N-able says is already exploited"
    5  headline: "N-able ships a fourth emergency hotfix in a month after a fully patched N-central server was compromised again through a brand-new flaw"
    6  summary: >
    7    N-able's N-central RMM platform has shipped four emergency hotfixes against three separate,
    8    unrelated authentication/RCE flaw sets since 1 August 2026. Huntress found on 2026-09-04 that a
    9    customer's already-patched N-central server was compromised again; N-able's Hotfix 3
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
        … 6 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 84-107
  108    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
  109      publisher: "CISA Known Exploited Vulnerabilities catalogue"
  110      date: "2026-09-08"
  111      role: corroborating
  112  closed_sources: []
  113  evidence:
        … 4 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 114-121
  122  verification: multi-source
  123  sourcing_note: >
  124    N-able's Active Incident dashboard and its Jason Murphy say CVE-2026-86218 has been observed
  125    exploited in the wild, while the Hotfix 4 release notes published alongside state no confirmed production
  126    exploitation. The scores of CVE-2026-86206 (6.9) and CVE-2026-86207 (7.7, low privileges required)
  127    come from the CNA record N-able assigned, because N-able's own hotfix post names the fixes but not
  128    the scores.
  129  confidence: high
  130  references:
  131    - "2026-08-03/cve-2026-18577-n-able-n-central-auth-bypass-exploited"
  132  deep_dive: true
  133  deep_dive_category: identity-infra
  134  org_triage: null
  135  classification:
  136    reliability: B
  137    credibility: 2
  138  watchlist_hit: false
  139  actions:
  140    - "Upgrade every self-hosted N-central server to 2026.3 Hotfix 4 (build 2026.3.1.14) now, even if already on Hotfix 3 — HF3 does not close CVE-2026-86218 — and restrict the console to a VPN or IP allowlist."
  141    - "Audit N-central user/role tables for accounts created without authorization, watching in particular for email addresses appended with an unexpected string such as \".invalid\"."
  142  updates:
  143    - at: "2026-12-13T14:33:23Z"
  144      run_id: 2026-12-13T1406Z-audit
  145      type: correction
  146      summary: >
  147        OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept and a public
  148        Nuclei detection template, where the analysis said no cited source described a public proof of
  149        concept. N-able calls the third flaw unrelated to the previously disclosed CVEs, and Huntress calls
  150        the second chain completely distinct from the August flaws; the analysis had attributed both
  151        statements to N-able. CISA added CVE-2026-86218 to its Known Exploited Vulnerabilities catalogue on
  152        2026-09-08.
  153      fields: [body, cves, sourcing_note, sources]
  154  migrated_from: null
  155  ---
  156  
  157  N-able's N-central — the remote-monitoring-and-management (RMM) platform MSPs use to centrally patch, monitor and remotely access their customers' servers and endpoints — has now shipped four emergency hotfixes in five weeks against three separate, mechanically unrelated flaw sets. The first, disclosed 1–2 August 2026 (CVE-2026-18556 / CVE-2026-18577), remains the one confirmed to have been exploited by the Storm-1175 ransomware actor with its StormEncryptor payload ([Huntress, 2026-08-03](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). What follows concerns the second and third flaw sets: Huntress calls the second chain completely distinct from the flaws N-able's August hotfixes addressed, and N-able calls the third unrelated to the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).
  158  
  159  Huntress's investigation of the second chain began on 4 September 2026, after a customer's fully patched N-central production server was compromised again ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Huntress reproduced and validated a working proof-of-concept authentication bypass against N-central 2026.3.1.10 and shared it with N-able, which shipped Hotfix 3 (build 2026.3.1.13, 2026-09-05) fixing two newly designated flaws ([N-able Status, 2026-09-05](https://status.n-able.com/2026/09/05/n-central-2026-3-hotfix-3-cve-2026-86206-and-cve-2026-86207/)): CVE-2026-86206, an access-control gap in N-central's internal API filter granting unauthorized access to internal-only APIs ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)), and CVE-2026-86207 (CVSS 7.7), an authentication bypass by primary weakness reaching the same internal APIs ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86207-cwe-305-authentication-bypass-by-primary-weakness-in-n-able-n-central-fdc4e7f222848fbd)). Huntress states this "net new exploit chain… potentially leverages one or both" of the two CVEs, but because logs on the compromised appliance had already rotated by the time of investigation, it cannot confirm which specific flaw the attacker used, nor rule out a third path.
  160  
  161  Hours after Hotfix 3 shipped, in the early morning of 6 September 2026, a third and independent researcher alerted N-able to a wholly separate zero-day: CVE-2026-86218, a pre-authentication remote-code-execution flaw (CWE-96, static code injection) rated CVSS 10.0 — the maximum possible score ([OffSeq Threat Radar, 2026-09-06](https://radar.offseq.com/threat/cve-2026-86218-cwe-96-improper-neutralization-of-directives-in-statically-saved-code-static-code-70cdd1c30c8772ef)). Huntress reports that both N-able's own Active Incident dashboard and N-able's Jason Murphy convey that this flaw has been exploited in the wild ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)) — Murphy's own quoted words state "Since the disclosures, a third, independent researcher alerted us to a new vulnerability that has been exploited in the wild"; Murphy separately confirmed on record that "this one is a Zero day." N-able's concurrently published Hotfix 4 release notes carry a narrower, conflicting statement — "we have no confirmations that this vulnerability has been exploited in production environments, but unpatched systems remain at risk" ([N-able Status, 2026-09-06](https://status.n-able.com/2026/09/06/n-central-2026-3-hotfix-4-cve-2026-86218/)) — leaving the vendor's own account internally inconsistent on confirmed exploitation while agreeing the flaw is a live zero-day. Hotfix 4 (build 2026.3.1.14) supersedes Hotfix 3 and is mandatory even for servers already running it; N-able-hosted (NCOD) instances were already remediated automatically.
  162  
  163  Across both the August and September chains, successful exploitation grants an attacker full administrative control over N-central's user and role management — the same privilege level normally reserved for trusted NOC and engineering staff ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). From there, an attacker can create rogue administrator accounts, push arbitrary scripts and jobs to every managed endpoint, and pivot into managed customer networks via N-central's built-in Take Control remote-access feature or by registering a persistent tunnel service ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Because N-central sits between an MSP and every customer network it manages, a single compromised instance is a force multiplier reaching every downstream client — a class of exposure directly relevant to any Swiss cantonal or communal administration that outsources IT operations to an MSP running this platform.
  164  
  165  Huntress's detection guidance differs from the August incident: rather than the Take Control feature, this activity targets the underlying API and appliance logs directly. Defenders should review N-central's `envoy_proxy_HTTPS.log` and `syslog ncentraldms` for URL-encoded internal-API-route access anomalies, and audit newly created user accounts for unusual naming conventions — Huntress specifically flags email addresses suffixed with `.invalid` or similar string manipulations designed to pass casual inspection ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). Reconnaissance for the September chain also probed the `remoteControlAction.do?method=getPierDetails` endpoint with specific appliance IDs to map the environment before exploitation. Huntress shared its reproduction directly with N-able ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)), and OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)).
  166  
  167  **Triage:** legitimate N-central administration routinely creates new users and pushes jobs across the managed fleet, so neither activity alone is a signal. For the September chain, the discriminator Huntress's own investigation supports is a newly created or role-elevated account whose creation coincides with anomalous internal-API access or unusual entries in the appliance's own logs. Huntress's discriminator for the separate August chain — a remote-control session from a support-style account (e.g. the default "MSP Support" identity) that targets a domain controller or other high-value host outside an expected support ticket or maintenance window — remains a valid signal for that earlier flaw set but is not the pattern Huntress observed for September's API/log-based activity.
  168  
  169  **Defender takeaway:** treat every self-hosted N-central instance as a high-value target regardless of prior patch level — a fully patched server was compromised again through a completely distinct flaw class within a month of the last emergency fix. Patch to Hotfix 4 now, restrict console exposure to a VPN or allowlist, enforce MFA on every N-central account, and audit for anomalous account creation and job/script pushes rather than relying on any single indicator.
  170  
  171  ## Correction — 2026-12-13T14:33:23Z
  172  
  173  OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept and a public Nuclei detection template ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)); the analysis had said no cited source described a public proof of concept. N-able calls the third flaw unrelated to the previously disclosed CVEs, while the description of the second chain as completely distinct from the August flaws is Huntress's ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)); the analysis had given both to N-able. CISA added CVE-2026-86218 to its Known Exploited Vulnerabilities catalogue on 2026-09-08 ([CISA KEV catalogue, 2026-09-08](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -80 +80 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -107,0 +108,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-09-08"+}
{+    role: corroborating+}
@@ -120,18 +124,5 @@ sourcing_note: >
  N-able's[-own statements on CVE-2026-86218's exploitation status conflict: the-] Active Incident dashboard and [-N-able's-]{+its+} Jason Murphy[-both-] say [-it-]{+CVE-2026-86218+} has been observed
  exploited in the wild, while the[-concurrently published-] Hotfix 4 release notes {+published alongside+} state no confirmed production
  exploitation. [-Both-]
[-  are carried; the dashboard and Murphy's on-record statement are weighted as the vendor's-]
[-  operative position given they are more specific and postdate the release notes' boilerplate-]
[-  hedge. CVE-2026-86206's CVSS (6.9, medium) comes from OffSeq Threat Radar's CNA-sourced record-]
[-  (Assigner: N-able) rather than from N-able's own hotfix-announcement blog post, which names the-]
[-  flaw's fix but not its score. N-able's own HF3 blog post describes both CVE-2026-86206 and-]
[-  CVE-2026-86207 jointly as "high-CVSS-rated"; the per-CVE CNA record-]{+The+} scores [-only CVE-2026-86207-]
[-  as High (7.7) and-]{+of+} CVE-2026-86206[-as Medium-] (6.9) [-— this entry follows the per-CVE score over the-]
[-  vendor blog's joint characterization. The CNA record's own CVSS v4.0 vector for-]{+and+} CVE-2026-86207 [-also encodes AT:P/PR:L (attack conditions present,-]{+(7.7,+} low privileges required)
  [-rather than the-]
[-  zero-privilege profile CVE-2026-86206 and CVE-2026-86218 both genuinely carry (AT:N/PR:N); this-]
[-  entry follows that vector and classifies CVE-2026-86207 as post-auth accordingly, distinct-]{+come+} from[-its two pre-auth sibling CVEs. Credibility is set to 2 rather than 1:-] the [-surrounding CVE-]
[-  and hotfix facts are solidly multi-source corroborated, but-]{+CNA record N-able assigned, because+} N-able's own [-communications are-]
[-  internally inconsistent on-]{+hotfix post names+} the [-entry's single most safety-critical fact (CVE-2026-86218's-]
[-  exploitation status), which falls short of-]{+fixes but not+}
  the [-independent confirmation credibility 1 requires.-]{+scores.+}
@@ -151 +142,12 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept and a public+}
{+      Nuclei detection template, where the analysis said no cited source described a public proof of+}
{+      concept. N-able calls the third flaw unrelated to the previously disclosed CVEs, and Huntress calls+}
{+      the second chain completely distinct from the August flaws; the analysis had attributed both+}
{+      statements to N-able. CISA added CVE-2026-86218 to its Known Exploited Vulnerabilities catalogue on+}
{+      2026-09-08.+}
{+    fields: [body, cves, sourcing_note, sources]+}
@@ -155 +157 @@ migrated_from: null
… the Storm-1175 ransomware actor with its StormEncryptor payload ([Huntress, 2026-08-03](https://www.huntress.com/blog/n-able-vulnerability-exploitation)). [-This entry covers-]{+What follows concerns+} the second and third flaw [-sets, which N-able itself describes as unrelated to-]{+sets: Huntress calls+} the [-August-]{+second+} chain {+completely distinct from the flaws N-able's August hotfixes addressed,+} and {+N-able calls the third unrelated+} to [-each other.-]{+the previously disclosed CVEs ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)).+}
@@ -163 +165,3 @@ Across both the August and September chains, successful exploitation grants an a
… with specific appliance IDs to map the environment before exploitation. [-No source cited in this entry describes a public proof-of-concept-]{+Huntress shared its reproduction directly with N-able ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation)), and OffSeq's record+} for [-any-]{+CVE-2026-86206, read on 2026-12-13, lists GitHub proofs+} of {+concept ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be)).+}

{+**Triage:** legitimate N-central administration routinely creates new users and pushes jobs across+} the [-three CVEs;-]{+managed fleet, so neither activity alone is a signal. For the September chain, the discriminator+} Huntress's own [-reproduction remained private and was shared directly-]{+investigation supports is a newly created or role-elevated account whose creation coincides+} with [-N-able.-]{+anomalous internal-API access or unusual entries in the appliance's own logs. Huntress's … (70 words, whole in the current state above) … set but is not the pattern Huntress observed for September's API/log-based activity.+}
@@ -167 +171,3 @@ Huntress's detection guidance differs from the August incident: rather than the
[-**Triage:** legitimate N-central administration routinely creates new users-]{+## Correction — 2026-12-13T14:33:23Z+}

{+OffSeq's record for CVE-2026-86206, read on 2026-12-13, lists GitHub proofs of concept+} and [-pushes jobs across-]{+a public Nuclei detection template ([OffSeq Threat Radar, 2026-09-05](https://radar.offseq.com/threat/cve-2026-86206-cwe-791-incomplete-filtering-of-special-elements-in-n-able-n-central-0d9778670482f7be));+} the [-managed fleet, so neither activity alone is-]{+analysis had said no cited source described+} a [-signal. For-]{+public proof of concept. N-able calls+} the [-September chain this entry covers,-]{+third flaw unrelated to+} the [-discriminator Huntress's own investigation supports is a newly created or role-elevated account whose creation coincides with anomalous internal-API access or unusual entries in-]{+previously disclosed CVEs, while+} the [-appliance's own logs. Huntress's discriminator for-]{+description of+} the [-separate August-]{+second+} chain [-— a remote-control session-]{+as completely distinct+} from[-a support-style account (e.g.-] the [-default "MSP Support" identity) that targets a domain controller or other high-value host outside an expected support ticket or maintenance window — remains a valid signal for that earlier flaw set but-]{+August flaws+} is [-not-]{+Huntress's ([Huntress, 2026-09-06](https://www.huntress.com/blog/n-able-vulnerability-exploitation));+} the [-pattern Huntress observed for September's API/log-based activity.-]{+analysis had given both to N-able. CISA added CVE-2026-86218 to its Known Exploited Vulnerabilities catalogue on 2026-09-08 ([CISA KEV catalogue, 2026-09-08](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}

# review entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md against 2e9ce722997bc98ff3c6cc85d20d6146224932a7 for 2026-12-11T0355Z-intel: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 2/3, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "JetBrains TeamCity On-Premises CVE-2026-136858: unauthenticated build-agent takeover rated Critical, exploitation attempts reported, all versions affected"
    5  headline: "TeamCity On-Premises CVE-2026-136858: build-agent takeover, exploitation attempts seen; update or patch"
    6  summary: >
    7    JetBrains rated CVE-2026-136858 in TeamCity On-Premises Critical on 2026-12-02: an unauthenticated attacker who can reach the server over HTTP(S) may impersonate an existing authorized build agent, intercept its builds and secrets and tamper with build results and artifacts. watchTowr says its honeypot network observed exploitation attempts on 2026-12-03, while JetBrains was not aware of exploitation at publication; the fix is 2026.1.7, 2026.2.3 or 2026.3, or a security patch plugin for 2021.2 and later.
    8  discovered_at: "2026-12-02T23:43:10Z"
    9  updated_at: "2026-12-04T04:26:50Z"
   10  event_date: "2026-12-02"
   11  run_id: 2026-12-02T2329Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, supply-chain, auth-bypass, pre-auth, actively-exploited, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["product:jetbrains-teamcity-on-premises"]
   18  techniques: [T1190, T1195.002]
   19  affected_products: ["JetBrains TeamCity On-Premises"]
   20  cves:
   21    - id: CVE-2026-136858
   22      cvss: "9.1"
   23      epss: null
   24      type: auth-bypass
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "All TeamCity On-Premises versions"
   29      fixed: "2026.1.7, 2026.2.3 and 2026.3 (a security patch plugin covers 2021.2 and later)"
   30  sources:
        … 3 sources record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 31-42
   43  closed_sources: []
   44  evidence:
        … 3 evidence record(s) unchanged since 2e9ce722997bc98ff3c6cc85d20d6146224932a7, lines 45-53
   54  verification: single-source
   55  sourcing_note: >
   56    JetBrains is the vendor of its own product and its advisory, which prints no numeric score, is the primary source; the CVSS score comes from the ENISA EUVD record with JetBrains as assigner. The exploitation attempts rest on watchTowr's own honeypot observation, and JetBrains' statement that it was not aware of exploitation dates from publication on 2026-12-02.
   57  confidence: high
   58  references:
   59    - 2026-09-06/jetbrains-cadence-teamcity-cve-2026-63077-breach
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: A
   65    credibility: 2
   66  watchlist_hit: false
   67  actions:
   68    - "Update every TeamCity On-Premises server to 2026.1.7, 2026.2.3 or 2026.3, or install the CVE-2026-136858 security patch plugin (2021.2 and later, no restart), then search teamcity-server.log for an existing agent presenting a different, non-empty authorization token and, on a hit, rotate the credentials passed to that agent's builds and treat its artifacts as untrusted."
   69  updates:
   70  … 2026-12-03T04:16:34Z improvement internal: Citation: the ENISA EUVD source pointed at the record API; it now points at the EUVD record page (EUVD-2026-141890), which carries the same record.
   78  … 2026-12-04T04:26:50Z update: watchTowr reports exploitation attempts against CVE-2026-136858 in TeamCity On-Premises, observed by its honeypot network on 2026-12-03, and says the attacker needs to guess a valid agent ID, where JetBrains was not aware of exploitation at publication on 2026-12-02.
   86    - at: "2026-12-11T04:47:29Z"
   87      run_id: 2026-12-11T0355Z-intel
   88      type: update
   89      internal: true
   90      summary: >
   91        CISA lists CVE-2026-136858 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   92        records.
   93      fields: [cves]
   94  migrated_from: null
   95  ---
   96  
   97  JetBrains says that, if exploited, CVE-2026-136858 may allow an unauthenticated attacker who can reach a TeamCity On-Premises server over HTTP(S) to impersonate an existing authorized build agent, and the attacker does not need a TeamCity user account ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). A successful exploitation could displace the legitimate agent and intercept the builds assigned to it, which can expose credentials and other secrets passed to the agent ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). The attacker could also falsify build results or publish tampered artifacts, and downstream builds that consume those artifacts could execute attacker-supplied code ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). All TeamCity On-Premises versions are affected; the fix is in 2026.1.7, 2026.2.3 and 2026.3, and a security patch plugin for 2021.2 and later installs without restarting the server ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). ENISA's vulnerability database, with JetBrains as assigner, records CVSS 3.1 base score 9.1 for the flaw with the vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890)). JetBrains fixed TeamCity Cloud itself and found no evidence that any Cloud environment was exploited through the flaw, and it was not aware of any active exploitation at publication ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). watchTowr labels the flaw exploited in the wild and says its Attacker Eye honeypot network observed exploitation attempts on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)); its page says the attacker needs to guess a valid agent ID and gives 1 as an example ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)).
   98  
   99  **Exposure:** every TeamCity On-Premises server reachable over HTTP(S), in every version, unless it runs 2026.1.7, 2026.2.3 or 2026.3 or has the patch plugin installed ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). JetBrains advises limiting server access to trusted networks, using a VPN or other network access controls for users and agents that connect from outside, and running the server and the build agents on separate hosts ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
  100  
  101  **Detection:** the server application log: JetBrains says to search `teamcity-server.log` for entries containing "of the existing agent, but different authorization token" and a non-empty token, then use the timestamp to check that the affected agent's hostname and source address match what is expected, and compare its connection history with the build logs, build results and published artifacts ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). If exploitation is suspected, JetBrains says to preserve the logs and build results, update or patch the server, rotate the credentials passed to potentially affected builds and treat artifacts from those builds as untrusted until verified ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
  102  
  103  **Triage:** entries with an empty token are expected and can be disregarded for this check, while a non-empty token may indicate an attempt to take over an existing build agent ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
  104  
  105  **Defender takeaway:** update to 2026.1.7, 2026.2.3 or 2026.3, or install the security patch plugin, which TeamCity 2026.2.2 and later can install automatically when automatic security patch installation is enabled ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). Do it now: watchTowr reports exploitation attempts on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). JetBrains also suggests, as an additional mitigation, allowing requests to `/app/agents` and its subpaths only from the addresses where legitimate build agents originate, including the outbound addresses of cloud agents and NAT gateways ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
  106  
  107  ## Update — 2026-12-04T04:26:50Z
  108  
  109  watchTowr's Rapid Reaction page, dated 2026-12-04, lists CVE-2026-136858 as exploited in the wild and says watchTowr observed exploitation attempts through its Attacker Eye honeypot network on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). The page says the attacker needs to guess a valid agent ID and gives 1 as an example ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). JetBrains' advisory, re-read on 2026-12-04, still says it was not aware of active exploitation at publication on 2026-12-02 and still gives the log check described under Detection ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2e9ce722997bc98ff3c6cc85d20d6146224932a7: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -27 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -85,0 +86,8 @@ updates:
  {+- at: "2026-12-11T04:47:29Z"+}
{+    run_id: 2026-12-11T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-136858 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves]+}

# review entries/2026-12-02/jetbrains-teamcity-on-premises-cve-2026-136858.md against 093c17e266d85f8157633cd605589fa7e0c045ad for 2026-12-04T0355Z-intel: current state and every change whole; collapsed: evidence 2/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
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
   27      status: [exploited, patch-available]
   28      affected: "All TeamCity On-Premises versions"
   29      fixed: "2026.1.7, 2026.2.3 and 2026.3 (a security patch plugin covers 2021.2 and later)"
   30  sources:
   31    - url: "https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/"
   32      publisher: "JetBrains TeamCity blog (Andrey Koltsov)"
   33      date: "2026-12-02"
   34      role: primary
   35    - url: "https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890"
   36      publisher: "ENISA EUVD (record EUVD-2026-141890, assigner JetBrains)"
   37      date: "2026-12-02"
   38      role: corroborating
   39    - url: "https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/"
   40      publisher: "watchTowr Intel (Rapid Reaction)"
   41      date: "2026-12-04"
   42      role: corroborating
   43  closed_sources: []
   44  evidence:
        … 2 evidence record(s) unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, lines 45-50
   51    - quote: "CVE-2026-136858 is being exploited in the wild, as reported by watchTowr."
   52      publisher: "watchTowr Intel (Rapid Reaction)"
   53      source_url: "https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/"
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
   78    - at: "2026-12-04T04:26:50Z"
   79      run_id: 2026-12-04T0355Z-intel
   80      type: update
   81      summary: >
   82        watchTowr reports exploitation attempts against CVE-2026-136858 in TeamCity On-Premises, observed by
   83        its honeypot network on 2026-12-03, where JetBrains was not aware of exploitation at publication on
   84        2026-12-02; the attacker needs network reach and a guessed valid agent ID, and no account. The entry
   85        moves to high priority with the log check and credential rotation in its action.
   86      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, priority]
   87  migrated_from: null
   88  ---
   89  
   90  JetBrains says that, if exploited, CVE-2026-136858 may allow an unauthenticated attacker who can reach a TeamCity On-Premises server over HTTP(S) to impersonate an existing authorized build agent, and the attacker does not need a TeamCity user account ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). A successful exploitation could displace the legitimate agent and intercept the builds assigned to it, which can expose credentials and other secrets passed to the agent ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). The attacker could also falsify build results or publish tampered artifacts, and downstream builds that consume those artifacts could execute attacker-supplied code ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). All TeamCity On-Premises versions are affected; the fix is in 2026.1.7, 2026.2.3 and 2026.3, and a security patch plugin for 2021.2 and later installs without restarting the server ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). ENISA's vulnerability database, with JetBrains as assigner, records CVSS 3.1 base score 9.1 for the flaw with the vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890)). JetBrains fixed TeamCity Cloud itself and found no evidence that any Cloud environment was exploited through the flaw, and it was not aware of any active exploitation at publication ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). watchTowr labels the flaw exploited in the wild and says its Attacker Eye honeypot network observed exploitation attempts on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)); its page says the attacker needs to guess a valid agent ID and gives 1 as an example ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)).
   91  
   92  **Exposure:** every TeamCity On-Premises server reachable over HTTP(S), in every version, unless it runs 2026.1.7, 2026.2.3 or 2026.3 or has the patch plugin installed ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). JetBrains advises limiting server access to trusted networks, using a VPN or other network access controls for users and agents that connect from outside, and running the server and the build agents on separate hosts ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
   93  
   94  **Detection:** the server application log: JetBrains says to search `teamcity-server.log` for entries containing "of the existing agent, but different authorization token" and a non-empty token, then use the timestamp to check that the affected agent's hostname and source address match what is expected, and compare its connection history with the build logs, build results and published artifacts ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). If exploitation is suspected, JetBrains says to preserve the logs and build results, update or patch the server, rotate the credentials passed to potentially affected builds and treat artifacts from those builds as untrusted until verified ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
   95  
   96  **Triage:** entries with an empty token are expected and can be disregarded for this check, while a non-empty token may indicate an attempt to take over an existing build agent ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
   97  
   98  **Defender takeaway:** update to 2026.1.7, 2026.2.3 or 2026.3, or install the security patch plugin, which TeamCity 2026.2.2 and later can install automatically when automatic security patch installation is enabled ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). Do it now: watchTowr reports exploitation attempts since 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). JetBrains also suggests, as an additional mitigation, allowing requests to `/app/agents` and its subpaths only from the addresses where legitimate build agents originate, including the outbound addresses of cloud agents and NAT gateways ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).
   99  
  100  ## Update — 2026-12-04T04:26:50Z
  101  
  102  watchTowr's Rapid Reaction page, dated 2026-12-04, lists CVE-2026-136858 as exploited in the wild and says watchTowr observed exploitation attempts through its Attacker Eye honeypot network on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). The page says the attacker needs to guess a valid agent ID and gives 1 as an example ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). JetBrains' advisory, re-read on 2026-12-04, still says it was not aware of active exploitation at publication on 2026-12-02 and still gives the log check described under Detection ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 093c17e266d85f8157633cd605589fa7e0c045ad: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "JetBrains TeamCity On-Premises CVE-2026-136858: unauthenticated build-agent takeover rated Critical, {+exploitation attempts reported,+} all versions affected"
headline: "TeamCity On-Premises CVE-2026-136858:[-unauthenticated-] build-agent [-takeover;-]{+takeover, exploitation attempts seen;+} update or [-install the patch plugin"-]{+patch"+}
@@ -7 +7 @@ summary: >
  JetBrains rated CVE-2026-136858 in TeamCity On-Premises Critical on 2026-12-02: an unauthenticated attacker who can reach the server over HTTP(S) may impersonate an existing authorized build agent, intercept its builds and secrets and tamper with build results and artifacts. [-The-]{+watchTowr says its honeypot network observed exploitation attempts on 2026-12-03, while JetBrains was not aware of exploitation at publication; the+} fix is 2026.1.7, 2026.2.3 or 2026.3, or a security patch plugin for 2021.2 and [-later; JetBrains is not aware of active exploitation as of 2026-12-02.-]{+later.+}
@@ -9 +9 @@ discovered_at: "2026-12-02T23:43:10Z"
updated_at: [-null-]{+"2026-12-04T04:26:50Z"+}
@@ -12 +12 @@ run_id: 2026-12-02T2329Z-intel
priority: [-notable-]{+high+}
@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, supply-chain, auth-bypass, pre-auth, {+actively-exploited,+} patch-available]
@@ -27 +27 @@ cves:
    status: [-[patch-available]-]{+[exploited, patch-available]+}
@@ -38,0 +39,4 @@ sources:
  {+- url: "https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/"+}
{+    publisher: "watchTowr Intel (Rapid Reaction)"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
@@ -46,0 +51,3 @@ evidence:
  {+- quote: "CVE-2026-136858 is being exploited in the wild, as reported by watchTowr."+}
{+    publisher: "watchTowr Intel (Rapid Reaction)"+}
{+    source_url: "https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/"+}
@@ -49 +56 @@ sourcing_note: >
  JetBrains is the vendor of its own product and its [-advisory-]{+advisory, which prints no numeric score,+} is the primary [-source. The-]{+source; the+} CVSS score [-is-]{+comes from+} the [-one ENISA's-]{+ENISA+} EUVD record[-carries-] with JetBrains as [-assigner, while the advisory itself prints no numeric score, so the two share one assessor. JetBrains says-]{+assigner. The exploitation attempts rest on watchTowr's own honeypot observation, and JetBrains' statement that+} it [-is-]{+was+} not aware of[-any active-] exploitation [-at publication.-]{+dates from publication on 2026-12-02.+}
@@ -61 +68 @@ actions:
  - "Update every TeamCity On-Premises server to 2026.1.7, 2026.2.3 or 2026.3, or install the CVE-2026-136858 security patch plugin (2021.2 and later, no [-restart)."-]{+restart), then search teamcity-server.log for an existing agent presenting a different, non-empty authorization token and, on a hit, rotate the credentials passed to that agent's builds and treat its artifacts as untrusted."+}
@@ -70,0 +78,9 @@ updates:
  {+- at: "2026-12-04T04:26:50Z"+}
{+    run_id: 2026-12-04T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      watchTowr reports exploitation attempts against CVE-2026-136858 in TeamCity On-Premises, observed by+}
{+      its honeypot network on 2026-12-03, where JetBrains was not aware of exploitation at publication on+}
{+      2026-12-02; the attacker needs network reach and a guessed valid agent ID, and no account. The entry+}
{+      moves to high priority with the log check and credential rotation in its action.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, tags, title, priority]+}
@@ -74 +90 @@ migrated_from: null
JetBrains says that, if exploited, CVE-2026-136858 may allow an unauthenticated attacker who can reach a TeamCity On-Premises server over HTTP(S) to impersonate an existing authorized build agent, and the attacker does not need a TeamCity user account ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). A successful exploitation could displace the legitimate agent and intercept the builds assigned to it, which can expose credentials and other secrets passed to the agent ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). The attacker could also falsify build results or publish tampered artifacts, and downstream builds that consume those artifacts could execute attacker-supplied code ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). All TeamCity On-Premises versions are affected; the fix is in 2026.1.7, 2026.2.3 and 2026.3, and a security patch plugin for 2021.2 and later installs without restarting the server ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). ENISA's vulnerability database, with JetBrains as assigner, records CVSS 3.1 base score 9.1 for the flaw with the vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N ([ENISA EUVD, 2026-12-02](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-141890)). JetBrains fixed TeamCity Cloud itself and found no evidence that any Cloud environment was exploited through the flaw, and it was not aware of any active exploitation at publication ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). {+watchTowr labels the flaw exploited in the wild and says its Attacker Eye honeypot network observed exploitation attempts on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)); its page says the attacker needs to guess a valid agent ID and gives 1 as an example ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)).+}
@@ -82 +98,5 @@ JetBrains says that, if exploited, CVE-2026-136858 may allow an unauthenticated
**Defender takeaway:** update to 2026.1.7, 2026.2.3 or 2026.3, or install the security patch plugin, which TeamCity 2026.2.2 and later can install automatically when automatic security patch installation is enabled ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)). {+Do it now: watchTowr reports exploitation attempts since 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)).+} JetBrains also suggests, as an additional mitigation, allowing requests to `/app/agents` and its subpaths only from the addresses where legitimate build agents originate, including the outbound addresses of cloud agents and NAT gateways ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).

{+## Update — 2026-12-04T04:26:50Z+}

{+watchTowr's Rapid Reaction page, dated 2026-12-04, lists CVE-2026-136858 as exploited in the wild and says watchTowr observed exploitation attempts through its Attacker Eye honeypot network on 2026-12-03 ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). The page says the attacker needs to guess a valid agent ID and gives 1 as an example ([watchTowr, 2026-12-04](https://watchtowr.com/intelligence/jetbrains-teamcity-authentication-bypass-cve-2026-136858/)). JetBrains' advisory, re-read on 2026-12-04, still says it was not aware of active exploitation at publication on 2026-12-02 and still gives the log check described under Detection ([JetBrains, 2026-12-02](https://blog.jetbrains.com/teamcity/2026/12/cve-2026-136858/)).+}

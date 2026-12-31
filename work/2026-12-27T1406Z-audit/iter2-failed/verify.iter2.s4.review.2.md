# review entries/2026-09-23/cve-2026-94127-f5-big-ip-apm-oauth-heap-overflow-rce.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 5/5, evidence 6/6, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-94127 — F5 BIG-IP APM: unauthenticated heap overflow in OAuth-profile processing reaches RCE on the TMM data plane (CVSS 9.8)"
    5  headline: "F5 confirms exploitation of an unauthenticated RCE in BIG-IP's OAuth authentication gateway"
    6  summary: >
    7    An unauthenticated, network-only attacker can trigger a heap-based buffer
    8    overflow in F5 BIG-IP Access Policy Manager's OAuth-profile handling,
    9    reaching remote code execution on the TMM data plane. F5 confirms active
   10    exploitation; the exposure is limited to APM systems with an access policy
   11    that act as an OAuth Authorization Server.
   12  discovered_at: "2026-09-23T04:42:00Z"
   13  updated_at: null
   14  event_date: "2026-09-22"
   15  run_id: 2026-09-23T0405Z-intel
   16  priority: critical
   17  immediate_action:
   18    title: "Patch or apply the emergency iRule to every BIG-IP APM that acts as an OAuth Authorization Server"
   19    action: >
   20      F5 confirms active exploitation of this unauthenticated RCE. Inventory every
   21      APM system with an access policy that acts as an OAuth Authorization
   22      Server and apply the engineering hotfix now, internet-facing ones first (21.1.0.2.0.30.22,
   23      17.5.1.9.0.160.12 or 17.1.3.5.0.41.14), or the emergency iRule from F5 Support
   24      where the hotfix cannot land immediately.
   25  tags: [vulnerabilities, rce, pre-auth, actively-exploited, cisa-kev, poc-public, identity]
   26  regions: [global]
   27  sectors: [public-sector]
   28  entities: ["product:f5-big-ip-access-policy-manager-apm"]
   29  techniques: [T1190]
   30  affected_products: ["F5 BIG-IP Access Policy Manager (APM)"]
   31  cves:
   32    - id: CVE-2026-94127
   33      cvss: "9.8"
   34      cvss_version: "3.1"
   35      epss: null
   36      type: memory-corruption
   37      vector: zero-click
   38      auth: pre-auth
   39      status: [exploited, cisa-kev, poc-public, patch-available]
   40      affected: "BIG-IP APM 21.1.0; 17.5.0–17.5.1; 17.1.0–17.1.3 (only with an APM access policy configured and the system acting as an OAuth Authorization Server)"
   41      fixed: "Hotfix-BIGIP-21.1.0.2.0.30.22; Hotfix-BIGIP-17.5.1.9.0.160.12; Hotfix-BIGIP-17.1.3.5.0.41.14; emergency iRule mitigation available via F5 Support"
   42  sources:
        … 5 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 43-62
   63  closed_sources: []
   64  evidence:
        … 6 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 65-82
   83  verification: multi-source
   84  sourcing_note: "F5's own advisory K000162605 could not be read directly. CERT-EU quotes its text, NCSC-NL carries F5's narrower condition, and the hotfix builds come from SecurityOnline."
   85  confidence: high
   86  references: []
   87  deep_dive: false
   88  deep_dive_category: null
   89  org_triage: null
   90  classification:
   91    reliability: A
   92    credibility: 1
   93  watchlist_hit: false
   94  actions:
   95    - "Inventory every BIG-IP APM system with an access policy that acts as an OAuth Authorization Server, and apply the engineering hotfix (21.1.0.2.0.30.22, 17.5.1.9.0.160.12 or 17.1.3.5.0.41.14) or the emergency iRule to each one now, internet-facing systems first."
   96  updates:
   97  … 2026-09-30T04:51:00Z improvement: watchTowr Labs published a patch-diff analysis on 2026-09-23 that makes the trigger public: an Authorization header longer than 0x4100 bytes sent to the OAuth UserInfo path overflows a fixed heap buffer and crashes the traffic-management process, and watchTowr shows a route from that crash to command execution.
  105    - at: "2026-12-27T14:57:31Z"
  106      run_id: 2026-12-27T1406Z-audit
  107      type: correction
  108      summary: >
  109        Only a BIG-IP APM system that has an access policy and acts as an OAuth Authorization Server is
  110        vulnerable, not every virtual server that pairs an access policy with an OAuth profile.
  111      fields: [actions, body, cves, immediate_action, sourcing_note, summary]
  112  migrated_from: null
  113  ---
  114  
  115  CVE-2026-94127 (CVSS 3.1: 9.8, CWE-122 heap-based buffer overflow) is a vulnerability in F5 BIG-IP Access Policy Manager (APM) reachable on the Traffic Management Microkernel (TMM) data plane — F5 states "this is a data plane issue; there is no control plane exposure" ([F5, via SecurityOnline, 2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/)). A system is vulnerable only when an access policy is configured and it acts as an OAuth Authorization Server, a condition NCSC-NL took over from F5 in its revision of 2026-09-23 ([NCSC-NL, 2026-09-22](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0386)). F5's first wording was wider: "When a BIG-IP APM access policy and an OAuth profile are configured on a virtual server, specific malicious traffic can lead to remote code execution (RCE)" ([F5, via SecurityOnline / Daily CyberSecurity, 2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/)). As SecurityOnline describes it, the OAuth-profile request-handling logic writes attacker-influenced data into a heap allocation without validating its size, corrupting adjacent heap memory and ultimately hijacking control flow inside TMM — exploitable by an unauthenticated, network-only attacker with no user interaction. Affected: BIG-IP APM 21.1.0, 17.5.0–17.5.1, and 17.1.0–17.1.3. Fixed via engineering hotfixes (Hotfix-BIGIP-21.1.0.2.0.30.22, Hotfix-BIGIP-17.5.1.9.0.160.12, Hotfix-BIGIP-17.1.3.5.0.41.14) ([SecurityOnline / Daily CyberSecurity, 2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/)); F5 also offers an emergency iRule mitigation through F5 Support for organizations that cannot immediately apply the hotfix. "The vendor confirmed active exploitation in the wild" ([CERT-EU, Security Advisory 2026-013, 2026-09-22](https://cert.europa.eu/publications/security-advisories/2026-013/)); CISA added it to KEV the same day ([CISA KEV, catalogue version 2026.09.22](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).
  116  
  117  Detection concept, directly from the vendor's own compromise-assessment guidance (vendor-neutral telemetry classes): repeated OAuth "UserInfo" request failures with an "invalid_token" error code from a single source in a short window (F5's own threshold is 10 or more occurrences) in the APM authentication log; an unexplained rise in the failed-OAuth-request counter relative to total OAuth requests, queryable via the platform's internal OAuth statistics; administrative-audit-log review around the same timestamps as any OAuth failure spike, correlated with a TMM process crash or core file caused by the microkernel entering an abort loop. F5's own framing: "at a high level, multiple OAuth authentication failures, followed by suspicious commands, shortly followed by a TMM SIGABRT is the combination that should lead to human review of the system" ([CERT-EU, Security Advisory 2026-013, 2026-09-22](https://cert.europa.eu/publications/security-advisories/2026-013/)) — no single signal is by itself an indicator of compromise. **Triage:** an isolated OAuth authentication failure or an occasional TMM restart happens in normal operation; the correlated sequence — failure spike, then suspicious commands, then a TMM crash — is the discriminator. Hardening: inventory every APM system that acts as an OAuth Authorization Server, since the exposure is entirely configuration-gated; apply the engineering hotfix or the emergency iRule; internet-facing instances of this authentication-gateway component are the highest remediation priority.
  118  
  119  **Defender takeaway:** an APM system that acts as an OAuth Authorization Server and has not applied the hotfix or the iRule mitigation is exposed to unauthenticated RCE right now — the configuration-gated exposure means a targeted inventory check, not a blanket assumption, decides which servers need immediate action.
  120  
  121  ## Improvement — 2026-09-30T04:51:00Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 177 words, lines 121-124
  125  ## Correction — 2026-12-27T14:57:31Z
  126  
  127  Only a BIG-IP APM system that has an access policy and acts as an OAuth Authorization Server is vulnerable, not every virtual server that pairs an access policy with an OAuth profile. F5 narrowed the condition and NCSC-NL added it to its advisory on 23 September 2026 ([NCSC-NL, 2026-09-22](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0386)). The affected versions and the hotfix builds are unchanged.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -10,2 +10,2 @@ summary: >
  exploitation; the exposure is limited to [-virtual servers configured-]{+APM systems+} with[-both-] an[-APM-] access policy
  [-and-]{+that act as+} an OAuth [-profile.-]{+Authorization Server.+}
@@ -18 +18 @@ immediate_action:
… "Patch or apply the emergency iRule to every BIG-IP APM [-virtual server pairing an access policy with-]{+that acts as+} an OAuth [-profile"-]{+Authorization Server"+}
@@ -20,7 +20,5 @@ immediate_action:
    F5 confirms active exploitation of this unauthenticated RCE. Inventory every[-virtual server that combines an-]
    APM {+system with an+} access policy [-with-]{+that acts as+} an OAuth [-profile. Apply-]{+Authorization+}
{+    Server and apply+} the engineering hotfix [-now (21.1.0.2.0.30.22 /-]{+now, internet-facing ones first (21.1.0.2.0.30.22,+}
    17.5.1.9.0.160.12 [-/-]
[-    17.1.3.5.0.41.14); where the hotfix cannot land immediately, request-]{+or 17.1.3.5.0.41.14), or+} the emergency iRule[-mitigation-] from F5 [-Support. Prioritise internet-facing-]
[-    instances.-]{+Support+}
{+    where the hotfix cannot land immediately.+}
@@ -35 +33,2 @@ cves:
    cvss: [-"9.8 (CVSS3.1) / 9.3 (CVSS4.0)"-]{+"9.8"+}
{+    cvss_version: "3.1"+}
@@ -41 +40 @@ cves:
    affected: "BIG-IP APM 21.1.0; 17.5.0–17.5.1; 17.1.0–17.1.3 [-(virtual server-]{+(only+} with an APM access policy [-AND-]{+configured and the system acting as+} an OAuth [-profile configured)"-]{+Authorization Server)"+}
@@ -85 +84 @@ verification: multi-source
sourcing_note: "F5's own advisory [-(my.f5.com K000162605) is a client-rendered SPA that returned only a loading shell on direct fetch and via the jina reader; relayed here via CERT-EU's advisory, which-]{+K000162605 could not be read directly. CERT-EU+} quotes {+its text, NCSC-NL carries+} F5's [-text directly, corroborated by two independent write-ups quoting-]{+narrower condition, and+} the [-same language."-]{+hotfix builds come from SecurityOnline."+}
@@ -96 +95 @@ actions:
  - "Inventory every BIG-IP APM [-virtual server pairing-]{+system with+} an access policy [-with-]{+that acts as+} an OAuth [-profile,-]{+Authorization Server,+} and[-patch or-] apply the {+engineering hotfix (21.1.0.2.0.30.22, 17.5.1.9.0.160.12 or 17.1.3.5.0.41.14) or the+} emergency iRule to each one [-now."-]{+now, internet-facing systems first."+}
@@ -105,0 +105,7 @@ updates:
  {+- at: "2026-12-27T14:57:31Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Only a BIG-IP APM system that has an access policy and acts as an OAuth Authorization Server is+}
{+      vulnerable, not every virtual server that pairs an access policy with an OAuth profile.+}
{+    fields: [actions, body, cves, immediate_action, sourcing_note, summary]+}
@@ -109 +115 @@ migrated_from: null
CVE-2026-94127 (CVSS 3.1: 9.8,[-CVSS 4.0: 9.3,-] CWE-122 heap-based buffer overflow) is a vulnerability in F5 BIG-IP … there is no control plane exposure" ([F5, via SecurityOnline, 2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/)). [-It triggers-]{+A system is vulnerable+} only [-on a virtual server configured with both-]{+when+} an[-APM-] access policy {+is configured+} and {+it acts as+} an OAuth [-profile.-]{+Authorization Server, a condition NCSC-NL took over from F5 in its revision of 2026-09-23 ([NCSC-NL, 2026-09-22](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0386)). F5's first wording was wider:+} "When a BIG-IP APM access policy and an OAuth profile … remote code execution (RCE)" ([F5, via SecurityOnline / Daily CyberSecurity, [-2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/)):-]{+2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/)). As SecurityOnline describes it,+} the OAuth-profile request-handling logic writes attacker-influenced data into a heap … 21.1.0, 17.5.0–17.5.1, and 17.1.0–17.1.3. Fixed via engineering hotfixes (Hotfix-BIGIP-21.1.0.2.0.30.22, Hotfix-BIGIP-17.5.1.9.0.160.12, [-Hotfix-BIGIP-17.1.3.5.0.41.14);-]{+Hotfix-BIGIP-17.1.3.5.0.41.14) ([SecurityOnline / Daily CyberSecurity, 2026-09-22](https://securityonline.info/big-ip-apm-vulnerability-cve-2026-94127/));+} F5 also offers an emergency iRule mitigation through F5 Support … it to KEV the same day ([CISA KEV, catalogue version [-2026.09.22](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)) with a 2026-09-25 remediation deadline.-]{+2026.09.22](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json)).+}
@@ -111 +117 @@ CVE-2026-94127 (CVSS 3.1: 9.8, CVSS 4.0: 9.3, CWE-122 heap-based buffer overflow
… a TMM crash — is the discriminator. Hardening: inventory every[-virtual server pairing an-] APM [-access policy with-]{+system that acts as+} an OAuth [-profile,-]{+Authorization Server,+} since the exposure is entirely configuration-gated; apply the engineering hotfix …
@@ -113 +119 @@ Detection concept, directly from the vendor's own compromise-assessment guidance
**Defender takeaway:** an [-APM+OAuth virtual server-]{+APM system+} that {+acts as an OAuth Authorization Server and+} has not applied the hotfix or the iRule mitigation is …
@@ -117,0 +124,4 @@ watchTowr Labs published a patch-diff analysis of CVE-2026-94127 on 2026-09-23 t

{+## Correction — 2026-12-27T14:57:31Z+}

{+Only a BIG-IP APM system that has an access policy and acts … (58 words, whole in the current state above) … 2026 ([NCSC-NL, 2026-09-22](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0386)). The affected versions and the hotfix builds are unchanged.+}

# review entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md against bdc1ea148a9830f045f877004ffe840eeeb6ab50 for 2026-12-13T1406Z-audit: current state and every change whole; collapsed: sources 7/9, evidence 6/7, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-82329 — JFrog Artifactory: an unauthenticated attacker gets administrative access under default configuration (CVSS 9.8)"
    5  headline: "JFrog patches a default-configuration authentication bypass that hands an unauthenticated network attacker full Artifactory admin"
    6  summary: >
    7    JFrog disclosed CVE-2026-82329 on 2026-08-28, a Critical (CVSS 9.8) authentication weakness in
    8    Artifactory that, under default configuration, lets an unauthenticated attacker with only
    9    network access obtain administrative privileges. Self-hosted branches across six release lines
   10    are affected; JFrog-hosted cloud instances were already remediated. The flaw is now confirmed
   11    under active exploitation, with attackers minting administrator tokens within days of the patch.
   12  discovered_at: "2026-09-01T04:11:32Z"
   13  updated_at: "2026-09-15T05:58:00Z"
   14  event_date: "2026-08-28"
   15  run_id: 2026-09-01T0411Z-intel
   16  priority: critical
   17  immediate_action:
   18    title: "Patch every self-hosted JFrog Artifactory instance now — active exploitation confirmed"
   19    action: >
   20      CVE-2026-82329 (CVSS 9.8) is a pre-auth authentication bypass that hands an unauthenticated
   21      network attacker full administrative access to Artifactory under default configuration, and
   22      watchTowr's Attacker Eye honeypot network has recorded real-world exploitation since 1
   23      September — attackers minting admin tokens and enumerating users, groups, credential sets and
   24      federated access topologies within days of the 28 August patch. Any unpatched, self-hosted,
   25      internet-reachable instance should be treated as already probed: patch to the fixed build for
   26      its branch (7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 or 7.161.20) immediately, then inspect JFrog Access and audit logs for admin-scoped tokens
   27      minted without a preceding interactive admin login and rotate every credential the instance
   28      held — an admin-compromised Artifactory instance is a software-supply-chain pivot point.
   29  tags: [vulnerabilities, rce, auth-bypass, patch-available, actively-exploited]
   30  regions: [global]
   31  sectors: [technology]
   32  entities: []
   33  techniques: [T1190, T1606]
   34  affected_products: ["JFrog Artifactory"]
   35  cves:
   36    - id: CVE-2026-82329
   37      cvss: "9.8"
   38      epss: "0.377"
   39      type: auth-bypass
   40      vector: zero-click
   41      auth: pre-auth
   42      status: [exploited, patch-available, cisa-kev]
   43      affected: "7.111.4–7.111.20, 7.117.0–7.117.27, 7.125.0–7.125.19, 7.133.0–7.133.28, 7.146.0–7.146.36, 7.161.0–7.161.19"
   44      fixed: "7.111.21 / 7.117.28 / 7.125.20 / 7.133.29 / 7.146.38 / 7.161.20"
   45  sources:
        … 3 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 46-57
   58    - url: "https://www.ionix.io/threat-center/cve-2026-82329/"
   59      publisher: "IONIX Threat Center"
   60      date: "2026-08-28"
   61      role: corroborating
        … 4 sources record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 62-77
   78    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   79      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   80      date: "2026-09-02"
   81      role: corroborating
   82  closed_sources: []
   83  evidence:
        … 6 evidence record(s) unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, lines 84-95
   96    - quote: "JFrog Artifactory Improper Authentication Vulnerability"
   97      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   98      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   99  verification: multi-source
  100  sourcing_note: "The vulnerability disclosure itself is corroborated by independent parties (JFrog's own advisory, GitHub Advisory Database, IONIX Threat Center). The 2026-09-02 exploitation-confirmation update traces to a single origin, watchTowr, restated by NCSC-CH, The Hacker News and SecurityWeek rather than independently confirmed by any of them; the 2026-09-14 detection-detail update traces to a second independent origin, Wiz Research, restated by NCSC-CH's own advisory update rather than independently confirmed, the same restates-not-corroborates pattern that keeps credibility at 2 rather than 1."
  101  confidence: high
  102  references: ["2026-08-28/cve-2026-66384-jfrog-artifactory-docker-cache-traversal-kev"]
  103  deep_dive: false
  104  deep_dive_category: null
  105  org_triage: null
  106  classification:
  107    reliability: A
  108    credibility: 2
  109  watchlist_hit: false
  110  actions:
  111    - "Upgrade every self-hosted Artifactory instance to its fixed build now — exploitation is confirmed, not hypothetical. On any instance that was internet-reachable and unpatched since 28 August, review JFrog Access and audit logs for admin-scoped tokens minted without a matching interactive admin login, and rotate every credential the instance held."
  112  updates:
  113  … 2026-09-02T04:40:00Z update: CVE-2026-82329 has moved from disclosed to actively exploited within days of the patch. NCSC Switzerland's advisory and watchTowr's own Attacker Eye honeypot telemetry both record active exploitation, and watchTowr names the mechanism: a default "phantom" join key in JFrog Access lets an unauthenticated attacker forge access and mint administrator-level credentials, which attackers are now using to enumerate users, groups, credential sets and federated access topologies. Priority moves to critical given confirmed exploitation of a pre-auth path to full admin control of CI/CD supply-chain infrastructure.
  125  … 2026-09-15T05:58:00Z update: Wiz Research has now published the specific exploitation pattern this entry previously said the vendor had withheld: an unauthenticated POST to Artifactory's registry-join endpoint returns an admin-scoped token, followed by one or more post-exploitation actions (config exfiltration, persistent admin accounts, credential minting, join-key theft, enumeration). NCSC Switzerland's advisory for this CVE was updated 2026-09-14 to point to Wiz's findings.
  135    - at: "2026-12-13T14:33:23Z"
  136      run_id: 2026-12-13T1406Z-audit
  137      type: update
  138      internal: true
  139      summary: >
  140        CISA lists CVE-2026-82329 in its Known Exploited Vulnerabilities catalog, which the CVE status now
  141        records. The immediate action now names the fixed build of each branch, as the CVE record and the
  142        analysis already state them. The IONIX page is dated by its publication date, 2026-08-28.
  143      fields: [cves, immediate_action, body, sources, evidence]
  144  migrated_from: null
  145  ---
  146  
  147  JFrog disclosed CVE-2026-82329 on 2026-08-28: an authentication weakness in Artifactory, its widely deployed CI/CD binary and artifact repository, that under default configuration lets an unauthenticated attacker with only network access obtain full administrative privileges ([GitHub Advisory Database, 2026-08-28](https://github.com/advisories/GHSA-c5pf-6p5j-gj87)). CVSS 3.1 base score is 9.8 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and the flaw carries CWE-287, Improper Authentication. JFrog has not published the specific request path or authentication defect being bypassed, so defenders cannot yet reason about a concrete exploitation signature beyond the precondition: a self-hosted, network-reachable instance still on its default configuration ([IONIX Threat Center, 2026-08-28](https://www.ionix.io/threat-center/cve-2026-82329/)).
  148  
  149  Self-hosted branches 7.111.4 through 7.111.20, 7.117.0 through 7.117.27, 7.125.0 through 7.125.19, 7.133.0 through 7.133.28, 7.146.0 through 7.146.36 and 7.161.0 through 7.161.19 are affected; fixes shipped the same day in 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 and 7.161.20 respectively, per each fixed release's own "CVEs Addressed" listing ([JFrog Artifactory Self-Managed Release Notes, 2026-08-28](https://docs.jfrog.com/releases/docs/artifactory-self-managed-releases)). JFrog's summary advisory table names the same six fixed versions but its "Versions" column is internally inconsistent for the 7.111 branch alone — it prints the fixed version, 7.111.21, as the range's own end rather than the last affected build — so the affected/fixed boundaries above are drawn from the per-release notes, the more granular and internally consistent source, rather than that summary column ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). JFrog-hosted cloud environments were already remediated before disclosure and need no customer action ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). No party reported observed in-the-wild exploitation at disclosure, but the flaw's own mechanics (pre-auth, no user interaction, network-reachable, full admin takeover) put it in the imminent-exploitation risk class for any instance an attacker could reach, particularly since Artifactory instances custody CI/CD credentials and build artifacts — a risk the update below confirms materialized within days. This is a distinct vulnerability from CVE-2026-66384, the Medium-severity, KEV-listed Docker-cache path-traversal bug on the same product already covered separately (patched 12 August) — this critical-severity flaw is the more severe of the two Artifactory vulnerabilities to surface within the same August 2026 release cycle.
  150  
  151  **Defender takeaway:** patch every self-hosted branch to its fixed build now; there is no configuration workaround published, only network exposure reduction. Because the vendor has withheld the specific bypass mechanism, treat any newly discovered administrator account, API key, or permission-group change on an unpatched instance as a compromise indicator requiring investigation rather than routine configuration drift, and review Artifactory's own access and audit logs for administrative-privilege API actions with no matching successful authentication event immediately preceding them.
  152  
  153  ## Update — 2026-09-02T04:40:00Z   … unchanged since bdc1ea148a9830f045f877004ffe840eeeb6ab50, 241 words, lines 153-160
  161  ## Update — 2026-09-15T05:58:00Z
  162  
  163  Wiz Research has now published the specific exploitation pattern this entry previously said the vendor had withheld. Between 1 and 8 September 2026, Wiz observed several threat actors successfully exploit this flaw, every initial exploitation following the same pattern: "an unauthenticated POST /access/api/v1/registry/join returning HTTP 200 or 201 with an admin-scoped token in the response body, followed by post-exploitation activities" ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)). Wiz describes the post-exploitation behavior as varying by actor rather than a single fixed chain, drawn from: configuration exfiltration via the system-configuration endpoint, creation of persistent administrator accounts, minting of long-lived credentials, theft of the instance's own join key from its security endpoint, and enumeration of users, repositories and tokens; some actors also attached their own SSH keys to newly created accounts. NCSC Switzerland's own advisory for this CVE was updated on 2026-09-14 to point administrators to Wiz's findings.
  164  
  165  **Defender takeaway (updated again):** the specific exploitation signature is now public: an unauthenticated POST to the registry-join endpoint returning a 200 or 201 with a token is the confirmable indicator, and it must be correlated with follow-on activity (new administrator accounts, configuration reads, token or credential enumeration, or a request for the instance's own join key) to distinguish exploitation from a false positive, since the join-request alone is not sufficient evidence on its own.

## This fire's changes, word by word (git diff -U0 --word-diff=plain bdc1ea148a9830f045f877004ffe840eeeb6ab50: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -26 +26 @@ immediate_action:
    its branch {+(7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 or 7.161.20)+} immediately, then inspect JFrog Access and audit logs for admin-scoped …
@@ -42 +42 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -60 +60 @@ sources:
    date: [-"2026-08-31"-]{+"2026-08-28"+}
@@ -77,0 +78,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-09-02"+}
{+    role: corroborating+}
@@ -91,0 +96,3 @@ evidence:
  {+- quote: "JFrog Artifactory Improper Authentication Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -127,0 +135,9 @@ updates:
  {+- at: "2026-12-13T14:33:23Z"+}
{+    run_id: 2026-12-13T1406Z-audit+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-82329 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records. The immediate action now names the fixed build of each branch, as the CVE record and the+}
{+      analysis already state them. The IONIX page is dated by its publication date, 2026-08-28.+}
{+    fields: [cves, immediate_action, body, sources, evidence]+}
@@ -131 +147 @@ migrated_from: null
… network-reachable instance still on its default configuration ([IONIX Threat Center, [-2026-08-31](https://www.ionix.io/threat-center/cve-2026-82329/)).-]{+2026-08-28](https://www.ionix.io/threat-center/cve-2026-82329/)).+}

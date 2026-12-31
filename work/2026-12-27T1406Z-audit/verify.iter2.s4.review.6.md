# review entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 8/8, evidence 7/7, updates 4/5, sections 1/4 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-82329 — JFrog Artifactory: an unauthenticated attacker may obtain administrative access under default configuration (CVSS 9.8)"
    5  headline: "Exploited JFrog Artifactory flaw may give an unauthenticated network attacker admin under default configuration"
    6  summary: >
    7    JFrog disclosed CVE-2026-82329 on 2026-08-28, a Critical (CVSS 9.8) authentication weakness in
    8    Artifactory that, under default configuration, may let an unauthenticated attacker with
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
   20      CVE-2026-82329 (CVSS 9.8) is a pre-auth authentication bypass that may give an unauthenticated
   21      network attacker administrative access to Artifactory under default configuration, and
   22      watchTowr reported on 1 September that its Attacker Eye honeypot network had recorded real-world
   23      exploitation — attackers minting admin tokens and enumerating users, groups, credential sets and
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
   38      epss: null
   39      type: auth-bypass
   40      vector: zero-click
   41      auth: pre-auth
   42      status: [exploited, patch-available, cisa-kev]
   43      affected: "7.111.4–7.111.20, 7.117.0–7.117.27, 7.125.0–7.125.19, 7.133.0–7.133.28, 7.146.0–7.146.36, 7.161.0–7.161.19"
   44      fixed: "7.111.21 / 7.117.28 / 7.125.20 / 7.133.29 / 7.146.38 / 7.161.20"
   45  sources:
        … 8 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 46-77
   78  closed_sources: []
   79  evidence:
        … 7 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 80-94
   95  verification: multi-source
   96  sourcing_note: "JFrog's own advisory is the origin of the disclosure, which GitHub's database and IONIX restate. watchTowr and Wiz Research each observed exploitation, the detection detail is from Wiz, and NCSC-CH relays both."
   97  confidence: high
   98  references: ["2026-08-28/cve-2026-66384-jfrog-artifactory-docker-cache-traversal-kev"]
   99  deep_dive: false
  100  deep_dive_category: null
  101  org_triage: null
  102  classification:
  103    reliability: A
  104    credibility: 2
  105  watchlist_hit: false
  106  actions:
  107    - "Upgrade every self-hosted Artifactory instance to its fixed build now — exploitation is confirmed, not hypothetical. On any instance that was internet-reachable and unpatched since 28 August, review JFrog Access and audit logs for admin-scoped tokens minted without a matching interactive admin login, and rotate every credential the instance held; check its plugins directory for Groovy plugins nobody deployed, which survive the upgrade."
  108  updates:
  109  … 2026-09-02T04:40:00Z update: CVE-2026-82329 has moved from disclosed to actively exploited within days of the patch. NCSC Switzerland's advisory and watchTowr's own Attacker Eye honeypot telemetry both record active exploitation, and watchTowr names the mechanism: a default "phantom" join key in JFrog Access lets an unauthenticated attacker forge access and mint administrator-level credentials, which attackers are now using to enumerate users, groups, credential sets and federated access topologies. Priority moves to critical given confirmed exploitation of a pre-auth path to full admin control of CI/CD supply-chain infrastructure.
  121  … 2026-09-15T05:58:00Z update: Wiz Research has now published the specific exploitation pattern this entry previously said the vendor had withheld: an unauthenticated POST to Artifactory's registry-join endpoint returns an admin-scoped token, followed by one or more post-exploitation actions (config exfiltration, persistent admin accounts, credential minting, join-key theft, enumeration). NCSC Switzerland's advisory for this CVE was updated 2026-09-14 to point to Wiz's findings.
  131  … 2026-12-13T14:33:23Z update internal: CISA lists CVE-2026-82329 in its Known Exploited Vulnerabilities catalog, which the CVE status now records. The immediate action now names the fixed build of each branch, as the CVE record and the analysis already state them. The IONIX page is dated by its publication date, 2026-08-28.
  140  … 2026-12-20T15:32:55Z correction: JFrog's advisory says the flaw may allow an unauthenticated attacker to obtain administrative privileges and publishes a workaround, an additional join key followed by an Access restart; Wiz reports that Groovy plugins dropped on compromised instances survive patching and that a stolen Access private.key lets attackers forge tokens after the upgrade.
  149    - at: "2026-12-27T15:05:03Z"
  150      run_id: 2026-12-27T1406Z-audit
  151      type: correction
  152      summary: >
  153        NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two:
  154        the NCSC post rests on watchTowr's.
  155      fields: [body, sourcing_note]
  156  migrated_from: null
  157  ---
  158  
  159  JFrog disclosed CVE-2026-82329 on 2026-08-28: an authentication weakness in Artifactory, its widely deployed CI/CD binary and artifact repository, that under default configuration may allow an unauthenticated attacker with network access to obtain administrative privileges ([GitHub Advisory Database, 2026-08-28](https://github.com/advisories/GHSA-c5pf-6p5j-gj87)). CVSS 3.1 base score is 9.8 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and the flaw carries CWE-287, Improper Authentication. The precondition is a self-hosted, network-reachable instance on its default configuration ([IONIX Threat Center, 2026-08-28](https://www.ionix.io/threat-center/cve-2026-82329/)); watchTowr told The Hacker News that instances without an additional join key receive a "phantom" join key attackers can abuse to mint administrator-level credentials ([The Hacker News, 2026-09-01](https://thehackernews.com/2026/09/attackers-exploit-critical-jfrog.html)). JFrog's advisory gives no request path; Wiz published the exploitation pattern on 2026-09-10 (see the update of 2026-09-15).
  160  
  161  Self-hosted branches 7.111.4 through 7.111.20, 7.117.0 through 7.117.27, 7.125.0 through 7.125.19, 7.133.0 through 7.133.28, 7.146.0 through 7.146.36 and 7.161.0 through 7.161.19 are affected, and the advisory lists the fixed builds 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 and 7.161.20; JFrog's advisory table prints the 7.111 range as ending at 7.111.21, its own fixed build ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). JFrog-hosted cloud environments were already remediated before disclosure and need no customer action ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). No party reported exploitation at disclosure; the updates below record it within days. This is a distinct vulnerability from CVE-2026-66384, the Medium-severity Docker-cache path-traversal bug on the same product already covered separately (advisory published 12 August) ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)).
  162  
  163  **Defender takeaway:** patch every self-hosted branch to its fixed build now. Where an instance cannot be upgraded at once, JFrog's workaround is to add a random hex value as `additionalJoinKeys` under shared security in `system.yaml` (or the matching environment variable in containers) and restart the Access service ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). On an unpatched instance, treat any new administrator account, API key or permission-group change as a compromise indicator. Wiz reports, in a section it added on 2026-09-17, that a Groovy user plugin dropped on compromised Artifactory instances survives patching and that a stolen Access `private.key` lets an attacker forge tokens after the upgrade, so an instance found with such plugins in its plugins directory needs its token certificate reset, not only an upgrade ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)).
  164  
  165  ## Update — 2026-09-02T04:40:00Z
  166  
  167  CVE-2026-82329 has moved from disclosed to actively exploited. NCSC Switzerland's advisory, created 2026-09-01, records the current exploitation status as "Actively Exploited" ([NCSC Switzerland Cyber Security Hub, 2026-09-01](https://security-hub.ncsc.admin.ch/#/posts/12902)), resting on watchTowr's report: "this moved from disclosure to real-world exploitation with uncomfortable efficiency," per watchTowr's Yordan Ganchev ([The Hacker News, 2026-09-01](https://thehackernews.com/2026/09/attackers-exploit-critical-jfrog.html)). Data from watchTowr's global Attacker Eye honeypot network shows attackers minting administrator tokens and enumerating users, groups, credential sets and federated access topologies ([SecurityWeek, 2026-09-01](https://www.securityweek.com/critical-jfrog-artifactory-vulnerability-reportedly-exploited-in-the-wild/)). watchTowr names the mechanism: the flaw sits in JFrog Access, the component that issues and validates Artifactory credentials, and an instance with no additional join key configured receives a default "phantom" join key that an unauthenticated attacker can abuse to forge access and mint administrator-level credentials ([The Hacker News, 2026-09-01](https://thehackernews.com/2026/09/attackers-exploit-critical-jfrog.html)) — reconnaissance consistent with staging a software-supply-chain pivot into the binaries and containers Artifactory distributes downstream. As of 1 September, CISA had not yet added CVE-2026-82329 to its Known Exploited Vulnerabilities catalog ([SecurityWeek, 2026-09-01](https://www.securityweek.com/critical-jfrog-artifactory-vulnerability-reportedly-exploited-in-the-wild/)).
  168  
  169  Given confirmed active exploitation of a pre-auth, no-interaction path to full administrative control of a system that custodies CI/CD credentials and build artifacts, this entry's priority moves to critical.
  170  
  171  **Defender takeaway (updated):** treat any unpatched, internet-reachable, self-hosted instance as already probed. Beyond patching, inspect Artifactory audit logs and JFrog Access logs for admin-scoped tokens minted with no preceding interactive admin login, review newly created or modified users, groups and permission targets, and rotate every credential the instance held.
  172  
  173  ## Update — 2026-09-15T05:58:00Z
  174  
  175  Wiz Research has now published the exploitation pattern, which JFrog's advisory does not give. Between 1 and 8 September 2026, Wiz observed several threat actors successfully exploit this flaw, every initial exploitation following the same pattern: "an unauthenticated POST /access/api/v1/registry/join returning HTTP 200 or 201 with an admin-scoped token in the response body, followed by post-exploitation activities" ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)). Wiz describes the post-exploitation behavior as varying by actor rather than a single fixed chain, drawn from: configuration exfiltration via the system-configuration endpoint, creation of persistent administrator accounts, minting of long-lived credentials, theft of the instance's own join key from its security endpoint, and enumeration of users, repositories and tokens; some actors also attached their own SSH keys to newly created accounts ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)). NCSC Switzerland's own advisory for this CVE was updated on 2026-09-14 to point administrators to Wiz's findings ([NCSC Switzerland Cyber Security Hub, 2026-09-01](https://security-hub.ncsc.admin.ch/#/posts/12902)).
  176  
  177  **Defender takeaway (updated again):** the specific exploitation signature is now public: an unauthenticated POST to the registry-join endpoint returning a 200 or 201 with a token is the confirmable indicator, and it must be correlated with follow-on activity (new administrator accounts, configuration reads, token or credential enumeration, or a request for the instance's own join key) to distinguish exploitation from a false positive, since the join-request alone is not sufficient evidence on its own.
  178  
  179  ## Correction — 2026-12-20T15:32:55Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 102 words, lines 179-182
  183  ## Correction — 2026-12-27T15:05:03Z
  184  
  185  NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two: the NCSC post rests on watchTowr's ([NCSC Switzerland Cyber Security Hub, 2026-09-01](https://security-hub.ncsc.admin.ch/#/posts/12902)). Wiz Research later observed exploitation on its own ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -96 +96 @@ verification: multi-source
sourcing_note: [-"The vulnerability disclosure itself is corroborated by independent parties (JFrog's-]{+"JFrog's+} own [-advisory, GitHub Advisory Database, IONIX Threat Center). The 2026-09-02 exploitation-confirmation update traces to a single origin, watchTowr, restated by NCSC-CH, The Hacker News and SecurityWeek rather than independently confirmed by any-]{+advisory is the origin+} of[-them;-] the [-2026-09-14 detection-detail update traces to a second independent origin,-]{+disclosure, which GitHub's database and IONIX restate. watchTowr and+} Wiz [-Research, restated by NCSC-CH's own advisory update rather than independently confirmed,-]{+Research each observed exploitation,+} the [-same restates-not-corroborates pattern that keeps credibility at 2 rather than 1."-]{+detection detail is from Wiz, and NCSC-CH relays both."+}
@@ -148,0 +149,7 @@ updates:
  {+- at: "2026-12-27T15:05:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two:+}
{+      the NCSC post rests on watchTowr's.+}
{+    fields: [body, sourcing_note]+}
@@ -160 +167 @@ Self-hosted branches 7.111.4 through 7.111.20, 7.117.0 through 7.117.27, 7.125.0
… status as "Actively Exploited" ([NCSC Switzerland Cyber Security Hub, 2026-09-01](https://security-hub.ncsc.admin.ch/#/posts/12902)), [-and-]{+resting on+} watchTowr's [-own telemetry independently caught the same activity:-]{+report:+} "this moved from disclosure to real-world exploitation with uncomfortable efficiency," …
@@ -168 +175 @@ Given confirmed active exploitation of a pre-auth, no-interaction path to full a
Wiz Research has now published the[-specific-] exploitation [-pattern this entry previously said the vendor had withheld.-]{+pattern, which JFrog's advisory does not give.+} Between 1 and 8 September 2026, Wiz observed several threat … actors also attached their own SSH keys to newly created [-accounts.-]{+accounts ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)).+} NCSC Switzerland's own advisory for this CVE was updated on 2026-09-14 to point administrators to Wiz's [-findings.-]{+findings ([NCSC Switzerland Cyber Security Hub, 2026-09-01](https://security-hub.ncsc.admin.ch/#/posts/12902)).+}
@@ -174,0 +182,4 @@ JFrog's advisory publishes a workaround for instances that cannot be upgraded at

{+## Correction — 2026-12-27T15:05:03Z+}

{+NCSC Switzerland's "Actively Exploited" status and watchTowr's report are one observation, not two: the NCSC post rests on watchTowr's ([NCSC Switzerland Cyber Security Hub, 2026-09-01](https://security-hub.ncsc.admin.ch/#/posts/12902)). Wiz Research later observed exploitation on its own ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)).+}

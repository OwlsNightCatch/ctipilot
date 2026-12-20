# review entries/2026-09-01/jfrog-artifactory-cve-2026-82329-default-config-admin-bypass.md against ccc202add47dabdf239dd37ccb8f46ecef5bba49 for 2026-12-20T1406Z-audit: current state and every change whole; collapsed: sources 8/8, evidence 7/7, updates 3/4, sections 2/3 (Read the file at those lines for any of them)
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
        … 8 sources record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 46-77
   78  closed_sources: []
   79  evidence:
        … 7 evidence record(s) unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, lines 80-94
   95  verification: multi-source
   96  sourcing_note: "The vulnerability disclosure itself is corroborated by independent parties (JFrog's own advisory, GitHub Advisory Database, IONIX Threat Center). The 2026-09-02 exploitation-confirmation update traces to a single origin, watchTowr, restated by NCSC-CH, The Hacker News and SecurityWeek rather than independently confirmed by any of them; the 2026-09-14 detection-detail update traces to a second independent origin, Wiz Research, restated by NCSC-CH's own advisory update rather than independently confirmed, the same restates-not-corroborates pattern that keeps credibility at 2 rather than 1."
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
  140    - at: "2026-12-20T15:32:55Z"
  141      run_id: 2026-12-20T1406Z-audit
  142      type: correction
  143      summary: >
  144        JFrog's advisory says the flaw may allow an unauthenticated attacker to obtain administrative
  145        privileges and publishes a workaround, an additional join key followed by an Access restart; Wiz
  146        reports that Groovy plugins dropped through the flaw survive patching and that a stolen Access
  147        private.key lets attackers forge tokens after the upgrade.
  148      fields: [actions, body, cves, headline, immediate_action, sources, summary, title]
  149  migrated_from: null
  150  ---
  151  
  152  JFrog disclosed CVE-2026-82329 on 2026-08-28: an authentication weakness in Artifactory, its widely deployed CI/CD binary and artifact repository, that under default configuration may allow an unauthenticated attacker with network access to obtain administrative privileges ([GitHub Advisory Database, 2026-08-28](https://github.com/advisories/GHSA-c5pf-6p5j-gj87)). CVSS 3.1 base score is 9.8 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and the flaw carries CWE-287, Improper Authentication. The precondition is a self-hosted, network-reachable instance on its default configuration ([IONIX Threat Center, 2026-08-28](https://www.ionix.io/threat-center/cve-2026-82329/)); watchTowr told The Hacker News that instances without an additional join key receive a "phantom" join key attackers can abuse to mint administrator-level credentials ([The Hacker News, 2026-09-01](https://thehackernews.com/2026/09/attackers-exploit-critical-jfrog.html)). JFrog's advisory gives no request path; Wiz published the exploitation pattern on 2026-09-10 (see the update of 2026-09-15).
  153  
  154  Self-hosted branches 7.111.4 through 7.111.20, 7.117.0 through 7.117.27, 7.125.0 through 7.125.19, 7.133.0 through 7.133.28, 7.146.0 through 7.146.36 and 7.161.0 through 7.161.19 are affected, and the advisory lists the fixed builds 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 and 7.161.20; JFrog's advisory table prints the 7.111 range as ending at 7.111.21, its own fixed build ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). JFrog-hosted cloud environments were already remediated before disclosure and need no customer action ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). No party reported exploitation at disclosure; the updates below record it within days. This is a distinct vulnerability from CVE-2026-66384, the Medium-severity Docker-cache path-traversal bug on the same product already covered separately (advisory published 12 August) ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)).
  155  
  156  **Defender takeaway:** patch every self-hosted branch to its fixed build now. Where an instance cannot be upgraded at once, JFrog's workaround is to add a random hex value as `additionalJoinKeys` under shared security in `system.yaml` (or the matching environment variable in containers) and restart the Access service ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). On an unpatched instance, treat any new administrator account, API key or permission-group change as a compromise indicator. Wiz reports, in a section it added on 2026-09-17, that a Groovy user plugin dropped through this flaw survives patching and that a stolen Access `private.key` lets an attacker forge tokens after the upgrade, so an instance found with such plugins in its plugins directory needs its token certificate reset, not only an upgrade ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)).
  157  
  158  ## Update — 2026-09-02T04:40:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 241 words, lines 158-165
  166  ## Update — 2026-09-15T05:58:00Z   … unchanged since ccc202add47dabdf239dd37ccb8f46ecef5bba49, 216 words, lines 166-171
  172  ## Correction — 2026-12-20T15:32:55Z
  173  
  174  JFrog's advisory publishes a workaround for instances that cannot be upgraded at once: add a random hex value as `additionalJoinKeys` under shared security in `system.yaml`, or the matching environment variable in containers, and restart the Access service ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). Wiz reports, in a section it added on 2026-09-17, that Groovy user plugins attackers dropped through this flaw survive patching, and that a stolen Access `private.key` lets them forge tokens after the upgrade, so an instance found with such plugins needs its token certificate reset as well as the upgrade ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)). JFrog's advisory says the flaw may allow an unauthenticated attacker to obtain administrative privileges.

## This fire's changes, word by word (git diff -U0 --word-diff=plain ccc202add47dabdf239dd37ccb8f46ecef5bba49: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4,2 +4,2 @@ kind: vulnerability
title: "CVE-2026-82329 — JFrog Artifactory: an unauthenticated attacker [-gets-]{+may obtain+} administrative access under default configuration (CVSS 9.8)"
headline: [-"JFrog patches a default-configuration authentication bypass that hands-]{+"Exploited JFrog Artifactory flaw may give+} an unauthenticated network attacker [-full Artifactory admin"-]{+admin under default configuration"+}
@@ -8 +8 @@ summary: >
  Artifactory that, under default configuration, [-lets-]{+may let+} an unauthenticated attacker with[-only-]
@@ -20,2 +20,2 @@ immediate_action:
    CVE-2026-82329 (CVSS 9.8) is a pre-auth authentication bypass that [-hands-]{+may give+} an unauthenticated
    network attacker[-full-] administrative access to Artifactory under default configuration, and
@@ -38 +38 @@ cves:
    epss: [-"0.377"-]{+null+}
@@ -54,4 +53,0 @@ sources:
[-  - url: "https://docs.jfrog.com/releases/docs/artifactory-self-managed-releases"-]
[-    publisher: "JFrog Artifactory Self-Managed Release Notes"-]
[-    date: "2026-08-28"-]
[-    role: corroborating-]
@@ -111 +107 @@ actions:
… matching interactive admin login, and rotate every credential the instance [-held."-]{+held; check its plugins directory for Groovy plugins nobody deployed, which survive the upgrade."+}
@@ -143,0 +140,9 @@ updates:
  {+- at: "2026-12-20T15:32:55Z"+}
{+    run_id: 2026-12-20T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      JFrog's advisory says the flaw may allow an unauthenticated attacker to obtain administrative+}
{+      privileges and publishes a workaround, an additional join key followed by an Access restart; Wiz+}
{+      reports that Groovy plugins dropped through the flaw survive patching and that a stolen Access+}
{+      private.key lets attackers forge tokens after the upgrade.+}
{+    fields: [actions, body, cves, headline, immediate_action, sources, summary, title]+}
@@ -147 +152 @@ migrated_from: null
… deployed CI/CD binary and artifact repository, that under default configuration [-lets-]{+may allow+} an unauthenticated attacker with[-only-] network access {+to+} obtain[-full-] administrative privileges ([GitHub Advisory Database, 2026-08-28](https://github.com/advisories/GHSA-c5pf-6p5j-gj87)). CVSS 3.1 base score is 9.8 (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) and the flaw carries CWE-287, Improper Authentication. [-JFrog has not published the specific request path or authentication defect being bypassed, so defenders cannot yet reason about a concrete exploitation signature beyond the precondition:-]{+The precondition is+} a self-hosted, network-reachable instance[-still-] on its default configuration ([IONIX Threat Center, [-2026-08-28](https://www.ionix.io/threat-center/cve-2026-82329/)).-]{+2026-08-28](https://www.ionix.io/threat-center/cve-2026-82329/)); watchTowr told The Hacker News that instances without an additional join … (47 words, whole in the current state above) … Wiz published the exploitation pattern on 2026-09-10 (see the update of 2026-09-15).+}
@@ -149 +154 @@ JFrog disclosed CVE-2026-82329 on 2026-08-28: an authentication weakness in Arti
… through 7.133.28, 7.146.0 through 7.146.36 and 7.161.0 through 7.161.19 are [-affected; fixes shipped-]{+affected, and+} the [-same day in-]{+advisory lists the fixed builds+} 7.111.21, 7.117.28, 7.125.20, 7.133.29, 7.146.38 and [-7.161.20 respectively, per each fixed release's own "CVEs Addressed" listing ([JFrog Artifactory Self-Managed Release Notes, 2026-08-28](https://docs.jfrog.com/releases/docs/artifactory-self-managed-releases)).-]{+7.161.20;+} JFrog's[-summary-] advisory table[-names the same six fixed versions but its "Versions" column is internally inconsistent for the 7.111 branch alone — it-] prints the [-fixed version, 7.111.21,-]{+7.111 range+} as [-the range's-]{+ending at 7.111.21, its+} own [-end rather than the last affected-]{+fixed+} build[-— so the affected/fixed boundaries above are drawn from the per-release notes, the more granular and internally consistent source, rather than that summary column-] ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). JFrog-hosted cloud environments were already remediated … no customer action ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). No party reported[-observed in-the-wild-] exploitation at [-disclosure, but-]{+disclosure;+} the [-flaw's own mechanics (pre-auth, no user interaction, network-reachable, full admin takeover) put it in the imminent-exploitation risk class for any instance an attacker could reach, particularly since Artifactory instances custody CI/CD credentials and build artifacts — a risk the update-]{+updates+} below [-confirms materialized-]{+record it+} within days. This is a distinct vulnerability from CVE-2026-66384, the [-Medium-severity, KEV-listed-]{+Medium-severity+} Docker-cache path-traversal bug on the same product already covered separately [-(patched-]{+(advisory published+} 12 August) [-— this critical-severity flaw is the more severe of the two Artifactory vulnerabilities to surface within the same August 2026 release cycle.-]{+([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)).+}
@@ -151 +156 @@ Self-hosted branches 7.111.4 through 7.111.20, 7.117.0 through 7.117.27, 7.125.0
**Defender takeaway:** patch every self-hosted branch to its fixed build [-now; there is no configuration-]{+now. Where an instance cannot be upgraded at once, JFrog's+} workaround [-published, only network exposure reduction. Because-]{+is to add a random hex value as `additionalJoinKeys` under shared security in `system.yaml` (or+} the [-vendor has withheld-]{+matching environment variable in containers) and restart+} the [-specific bypass mechanism,-]{+Access service ([JFrog Security Advisories, 2026-08-28](https://docs.jfrog.com/releases/docs/jfrog-security-advisories)). On an unpatched instance,+} treat any [-newly discovered-]{+new+} administrator account, API [-key,-]{+key+} or permission-group change[-on an unpatched instance-] as a compromise [-indicator requiring investigation rather than routine configuration drift, and review Artifactory's own access-]{+indicator. Wiz reports, in a section it added on 2026-09-17, that a Groovy user plugin dropped through this flaw survives patching+} and [-audit logs for administrative-privilege API actions-]{+that a stolen Access `private.key` lets an attacker forge tokens after the upgrade, so an instance found+} with [-no matching successful authentication event immediately preceding them.-]{+such plugins in its plugins directory needs its token certificate reset, not only an upgrade ([Wiz Research, 2026-09-10](https://www.wiz.io/blog/artifactory-under-attack-in-the-wild-exploitation-of-cve-2026-42016-cve-2026-4201)).+}
@@ -165,0 +171,4 @@ Wiz Research has now published the specific exploitation pattern this entry prev

{+## Correction — 2026-12-20T15:32:55Z+}

{+JFrog's advisory publishes a workaround for instances that cannot be upgraded at … (108 words, whole in the current state above) … says the flaw may allow an unauthenticated attacker to obtain administrative privileges.+}

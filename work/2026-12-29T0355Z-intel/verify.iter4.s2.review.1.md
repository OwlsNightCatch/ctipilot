# review entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 2/2, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "W3C breach through the Nu HTML Checker: unauthenticated code execution in the self-hosted validator service (CVE-2026-161211)"
    5  headline: "W3C: an attacker entered through its HTML validator; self-hosted checker services need 26.12.22"
    6  summary: >
    7    W3C says an attacker ran commands on its Nu HTML Checker servers on 2026-12-19 and over 32 hours moved through internal systems, copying hashed account passwords and copying or reading a number of staff and board mailboxes; W3C says it discovered a second, smaller intrusion on 26 December. The project rates the flaw CVSS 9.8, under CVE-2026-161211: anyone running the checker as a web service should upgrade to 26.12.22 and treat an exposed instance as possibly compromised.
    8  discovered_at: "2026-12-23T04:27:00Z"
    9  updated_at: "2026-12-29T04:46:00Z"
   10  event_date: "2026-12-19"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, pre-auth, data-breach, patch-available]
   15  regions: [global]
   16  sectors: [technology]
   17  entities: ["incident:w3c-infrastructure-intrusion-2026-12"]
   18  techniques: [T1190, T1059, T1078, T1552.001, T1552.004, T1021.004, T1114.002]
   19  affected_products: ["Nu HTML Checker"]
   20  cves:
   21    - id: CVE-2026-161211
   22      cvss: "9.8"
   23      cvss_version: "3.1"
   24      type: rce
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available]
   28      affected: "Nu HTML Checker before 26.12.22 run as a web service"
   29      fixed: "26.12.22"
   30  sources:
        … 2 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 31-38
   39  closed_sources: []
   40  evidence:
        … 2 evidence record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 41-44
   45  verification: single-source-victim
   46  sourcing_note: >
   47    The intrusion rests on W3C's own report alone; the flaw, its conditions and the fix rest on the checker project's advisory, which scores it CVSS 9.8.
   48  confidence: high
   49  references: []
   50  deep_dive: false
   51  deep_dive_category: null
   52  org_triage: null
   53  classification:
   54    reliability: B
   55    credibility: 2
   56  watchlist_hit: false
   57  actions:
   58    - "Find every Nu HTML Checker run as a web service (servlet, vnu.war or Docker image), and any service passing untrusted schema URLs to vnu or SimpleDocumentValidator, and upgrade it to 26.12.22, or until then keep it from untrusted clients or have a reverse proxy reject schema and preset values not in the presets file, in query strings and POST bodies; on instances untrusted clients could reach, rotate every credential the checker's service user could read."
   59  updates:
   60    - at: "2026-12-29T04:46:00Z"
   61      run_id: 2026-12-29T0355Z-intel
   62      type: update
   63      change:
   64        kind: exploited
   65        line: "W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22."
   66      summary: >
   67        An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and
   68        has temporarily disabled more public services, publication tools among them, expecting to reopen
   69        them in early January.
   70      fields: [body, cves, sourcing_note, summary, title]
   71  migrated_from: null
   72  ---
   73  On 19 December an attacker used a flaw in W3C's public Nu HTML Checker to run commands on the validator servers, then over 32 hours reached many internal servers, configuration management and source repositories with SSH keys and system passwords found on the way ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). W3C says the directory holding account password hashes was copied, a number of staff and board mailboxes were copied or read, and it detected the intrusion on 20 December through an alert about an access token it had not created ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). A later update to the post says W3C discovered a secondary intrusion of smaller scope on 26 December and disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The project's advisory says that when the checker runs as a web service (`nu.validator.servlet.Main`, `vnu.war` or the Docker image), an unauthenticated request can run arbitrary commands as the service user: the checker fetched and compiled any schema the `schema` and `preset` parameters named, and a Schematron schema became XSLT run by the bundled Saxon 9.1 with Java extension functions enabled ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)). W3C also says internal databases with member and participant records were exposed ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The fix is 26.12.22; the command-line checker is not affected by itself, but a service that passes untrusted schema URLs to it, or to the library class SimpleDocumentValidator, is ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).
   74  
   75  **Exposure:** a self-hosted checker service that untrusted clients can reach; an instance built with the Maven artifact and its Saxon-HE version refuses the Java calls but still lets the request read local files ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).
   76  
   77  **Detection:** access logs of the checker or its reverse proxy for `schema` or `preset` values that are not from the presets file, bearing in mind that a POST body usually does not appear in access logs ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)); on the host, process execution by the checker's service user and new tokens or keys.
   78  
   79  **Defender takeaway:** upgrade; until then, either keep the service away from untrusted clients or have a reverse proxy reject every `schema` or `preset` value not in the presets file, in query strings and POST bodies, and treat a server that was reachable as possibly compromised ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)). W3C asks account holders to change their password and any other that reused it, and warns of phishing quoting real W3C conversations and of requests to change bank details ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)).
   80  
   81  ## Update — 2026-12-29T04:46:00Z
   82  
   83  An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The flaw W3C says its 19 December attacker used now has CVE-2026-161211, which the checker project's advisory, updated 28 December, rates critical and fixes in 26.12.22 ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/), [validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -4 +4 @@ kind: incident
… HTML Checker: unauthenticated code execution in the self-hosted validator service [-(no CVE)"-]{+(CVE-2026-161211)"+}
@@ -7 +7 @@ summary: >
… and copying or reading a number of staff and board [-mailboxes.-]{+mailboxes; W3C says it discovered a second, smaller intrusion on 26 December.+} The project rates the flaw CVSS 9.8, [-with no CVE:-]{+under CVE-2026-161211:+} anyone running the checker as a web service should upgrade …
@@ -9 +9 @@ discovered_at: "2026-12-23T04:27:00Z"
updated_at: [-null-]{+"2026-12-29T04:46:00Z"+}
@@ -20 +20,10 @@ affected_products: ["Nu HTML Checker"]
cves:
  [-[]-]{+- id: CVE-2026-161211+}
{+    cvss: "9.8"+}
{+    cvss_version: "3.1"+}
{+    type: rce+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited, patch-available]+}
{+    affected: "Nu HTML Checker before 26.12.22 run as a web service"+}
{+    fixed: "26.12.22"+}
@@ -38 +47 @@ sourcing_note: >
… rest on the checker project's advisory, which scores it CVSS [-9.8 and names no CVE.-]{+9.8.+}
@@ -50 +59,12 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-29T04:46:00Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    change:+}
{+      kind: exploited+}
{+      line: "W3C says it discovered a second, smaller intrusion on 26 December; the validator flaw now has CVE-2026-161211, fixed in 26.12.22."+}
{+    summary: >+}
{+      An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and+}
{+      has temporarily disabled more public services, publication tools among them, expecting to reopen+}
{+      them in early January.+}
{+    fields: [body, cves, sourcing_note, summary, title]+}
@@ -53 +73 @@ migrated_from: null
… about an access token it had not created ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). {+A later update to the post says W3C discovered a secondary intrusion of smaller scope on 26 December and disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)).+} The project's advisory says that when the checker runs as …
@@ -59,0 +80,4 @@ On 19 December an attacker used a flaw in W3C's public Nu HTML Checker to run co

{+## Update — 2026-12-29T04:46:00Z+}

{+An update to W3C's post says it discovered a secondary intrusion of … (68 words, whole in the current state above) … December, rates critical and fixes in 26.12.22 ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/), [validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).+}

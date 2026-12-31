# review entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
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
   14  tags: [vulnerabilities, rce, pre-auth, data-breach, patch-available, actively-exploited, cisa-kev]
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
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "Nu HTML Checker before 26.12.22 run as a web service"
   29      fixed: "26.12.22"
   30  sources:
        … 2 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 31-38
   39    - url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   40      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   41      date: "2026-12-29"
   42      role: corroborating
   43  closed_sources: []
   44  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 45-48
   49    - quote: "Validator Nu.Validator Improper Control of Generation of Code Vulnerability"
   50      publisher: "CISA Known Exploited Vulnerabilities catalogue"
   51      source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
   52  verification: single-source-victim
   53  sourcing_note: >
   54    The intrusion rests on W3C's own report alone; the flaw, its conditions and the fix rest on the checker project's advisory, which scores it CVSS 9.8.
   55  confidence: high
   56  references: []
   57  deep_dive: false
   58  deep_dive_category: null
   59  org_triage: null
   60  classification:
   61    reliability: B
   62    credibility: 2
   63  watchlist_hit: false
   64  actions:
   65    - "Find every Nu HTML Checker run as a web service (servlet, vnu.war or Docker image), and any service passing untrusted schema URLs to vnu or SimpleDocumentValidator, and upgrade it to 26.12.22, or until then keep it from untrusted clients or have a reverse proxy reject schema and preset values not in the presets file, in query strings and POST bodies; on instances untrusted clients could reach, rotate every credential the checker's service user could read."
   66  updates:
   67  … 2026-12-29T04:46:00Z update: An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January. The validator flaw now has CVE-2026-161211, rated critical and fixed in 26.12.22.
   79    - at: "2026-12-31T04:51:00Z"
   80      run_id: 2026-12-31T0355Z-intel
   81      type: update
   82      internal: true
   83      summary: >
   84        CISA lists CVE-2026-161211 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   85        records.
   86      fields: [cves, evidence, sources, tags]
   87  migrated_from: null
   88  ---
   89  On 19 December an attacker used a flaw in W3C's public Nu HTML Checker to run commands on the validator servers, then over 32 hours reached many internal servers, configuration management and source repositories with SSH keys and system passwords found on the way ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). W3C says the directory holding account password hashes was copied, a number of staff and board mailboxes were copied or read, and it detected the intrusion on 20 December through an alert about an access token it had not created ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). A later update to the post says W3C discovered a secondary intrusion of smaller scope on 26 December and disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The project's advisory says that when the checker runs as a web service (`nu.validator.servlet.Main`, `vnu.war` or the Docker image), an unauthenticated request can run arbitrary commands as the service user: the checker fetched and compiled any schema the `schema` and `preset` parameters named, and a Schematron schema became XSLT run by the bundled Saxon 9.1 with Java extension functions enabled ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)). W3C also says internal databases with member and participant records were exposed ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The fix is 26.12.22; the command-line checker is not affected by itself, but a service that passes untrusted schema URLs to it, or to the library class SimpleDocumentValidator, is ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).
   90  
   91  **Exposure:** a self-hosted checker service that untrusted clients can reach; an instance built with the Maven artifact and its Saxon-HE version refuses the Java calls but still lets the request read local files ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).
   92  
   93  **Detection:** access logs of the checker or its reverse proxy for `schema` or `preset` values that are not from the presets file, bearing in mind that a POST body usually does not appear in access logs ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)); on the host, process execution by the checker's service user and new tokens or keys.
   94  
   95  **Defender takeaway:** upgrade; until then, either keep the service away from untrusted clients or have a reverse proxy reject every `schema` or `preset` value not in the presets file, in query strings and POST bodies, and treat a server that was reachable as possibly compromised ([validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)). W3C asks account holders to change their password and any other that reused it, and warns of phishing quoting real W3C conversations and of requests to change bank details ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)).
   96  
   97  ## Update — 2026-12-29T04:46:00Z
   98  
   99  An update to W3C's post says it discovered a secondary intrusion of smaller scope on 26 December and has temporarily disabled more public services, publication tools among them, expecting to reopen them in early January ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/)). The flaw W3C says its 19 December attacker used now has CVE-2026-161211, which the checker project's advisory, updated 28 December, rates critical and fixes in 26.12.22 ([W3C, 2026-12-21](https://www.w3.org/blog/2026/security-incident-of-19-20-december-2026/), [validator project, 2026-12-22](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, rce, pre-auth, data-breach, [-patch-available]-]{+patch-available, actively-exploited, cisa-kev]+}
@@ -27 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -38,0 +39,4 @@ sources:
  {+- url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -44,0 +49,3 @@ evidence:
  {+- quote: "Validator Nu.Validator Improper Control of Generation of Code Vulnerability"+}
{+    publisher: "CISA Known Exploited Vulnerabilities catalogue"+}
{+    source_url: "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"+}
@@ -71,0 +79,8 @@ updates:
  {+- at: "2026-12-31T04:51:00Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-161211 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources, tags]+}

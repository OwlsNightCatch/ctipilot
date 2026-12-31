# review entries/2026-07-03/cve-2026-57517-control-web-panel-pre-auth-sqli-to-rce.md against f218f53cb69b0c1cddd97e6c03f48dd232f86e91 for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 2/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-57517 — Control Web Panel: pre-auth blind SQL injection to web-shell RCE (CVSS 9.8)"
    5  headline: "CVE-2026-57517 — Control Web Panel: pre-auth SQLi to RCE via INTO DUMPFILE (CVSS 9.8)"
    6  summary: "CCB Belgium warned of CVE-2026-57517, a CVSS 9.8 pre-authentication blind SQL injection in the userRes parameter of Control Web Panel (CWP) that chains via INTO DUMPFILE to a PHP web shell and server compromise as the cwpsvc account. The attacker must know or correctly guess the username of a valid non-root account. A proof of concept is public. The fix (0.9.8.1225) shipped in May 2026, so any internet-facing CWP not updated since then is exposed. CCB had no evidence of exploitation in the wild as of 2026-07-03."
    7  discovered_at: "2026-07-03T18:25:00Z"
    8  updated_at: null
    9  event_date: 2026-07-01
   10  run_id: 2026-07-03T1809Z-intel
   11  priority: high
   12  immediate_action: null
   13  tags:
   14    - vulnerabilities
   15    - rce
   16    - sqli
   17    - pre-auth
   18    - patch-available
   19  regions:
   20    - global
   21  sectors:
   22    - technology
   23    - education
   24  entities: []
   25  techniques: [T1190, T1505.003]
   26  affected_products: ["Control Web Panel"]
   27  cves:
   28    - id: CVE-2026-57517
   29      cvss: "9.8"
   30      epss: null
   31      type: rce
   32      vector: zero-click
   33      auth: pre-auth
   34      status:
   35        - poc-public
   36        - patch-available
   37      affected: "Control Web Panel < 0.9.8.1225 (the attacker needs the username of a valid non-root account)"
   38      fixed: "0.9.8.1225"
   39  sources:
        … 2 sources record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 40-45
   46    - url: "https://karmainsecurity.com/KIS-2026-12"
   47      publisher: "Karma(In)Security (KIS-2026-12, the discoverer)"
   48      date: "2026-07-01"
   49      role: primary
   50  closed_sources: []
   51  evidence:
        … 2 evidence record(s) unchanged since f218f53cb69b0c1cddd97e6c03f48dd232f86e91, lines 52-55
   56  verification: single-source
   57  sourcing_note: "The discoverer's advisory KIS-2026-12 carries the technical detail, the proof of concept and the fixed version. The vendor changelog dates that release but does not mention the flaw."
   58  confidence: high
   59  references: []
   60  deep_dive: false
   61  deep_dive_category: null
   62  org_triage: null
   63  classification:
   64    reliability: B
   65    credibility: 2
   66  watchlist_hit: false
   67  actions:
   68    - "**Update internet-facing Control Web Panel instances to 0.9.8.1225 or later now.** The fix predates the public CVE by ~2 months, so any host not updated since May 2026 is exposed."
   69    - "Treat patching as insufficient for compromise: check web-accessible directories under the CWP docroot (the discoverer names the Roundcube logs directory) for planted .php web shells before considering a previously-exposed host clean."
   70    - "Search logs that record request bodies, such as a web application firewall or the database query log, for SQL syntax (UNION, SLEEP(), INTO DUMPFILE/OUTFILE) in the userRes POST parameter, and alert on the cwpsvc service account starting a shell. Ordinary access logs do not hold POST bodies."
   71  updates:
   72    - at: "2026-12-31T07:44:21Z"
   73      run_id: 2026-12-27T1406Z-audit
   74      type: correction
   75      summary: >
   76        Exploitation has a condition the first version left out: the attacker must know or correctly guess
   77        the username of a valid non-root account on the instance.
   78      fields: [actions, affected_products, body, classification, cves, sources, sourcing_note, summary, techniques, verification]
   79  migrated_from: null
   80  ---
   81  
   82  CCB Belgium published a fresh advisory for CVE-2026-57517, a pre-authentication blind SQL injection in Control Web Panel — the widely deployed Linux hosting/server-management platform formerly known as CentOS Web Panel ([CCB, 2026-07-03](https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)). The vulnerable input is the `userRes` POST parameter in the CWP user module; insufficient sanitisation lets an unauthenticated attacker inject SQL that runs with the backend database's privileges (CWE-89, CVSS 3.1 9.8 `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) ([CCB, 2026-07-03](https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)). Exploitation requires the attacker to know or correctly guess the username of a valid non-root account on the instance ([Karma(In)Security, 2026-07-01](https://karmainsecurity.com/KIS-2026-12)). The disclosed chain uses `INTO DUMPFILE` to blind-write an attacker-controlled PHP web shell into a web-accessible directory without needing query output or credentials; the shell then executes commands as the `cwpsvc` service account, yielding full server compromise ([CCB, 2026-07-03](https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)). CCB states there is no evidence of in-the-wild exploitation yet but flags the pre-auth, no-interaction nature and CWP's large internet-facing footprint as a high-priority risk. The vendor changelog shows 0.9.8.1225 shipped 2026-05-06, before the flaw was disclosed, so instances left unpatched since the silent fix remain exposed today ([Control Web Panel changelog, 2026-05-06](https://control-webpanel.com/changelog)). **Defender takeaway:** the login URL carries the account name, so do not count on usernames staying secret; patch immediately, and because the fix does not remediate prior compromise, retro-hunt exposed hosts for web shells and anomalous `cwpsvc` child processes rather than assuming a patched box is clean.
   83  
   84  ## Correction — 2026-12-31T07:44:21Z
   85  
   86  Exploitation has a condition the first version left out: the attacker must know or correctly guess the username of a valid non-root account on the instance ([Karma(In)Security, 2026-07-01](https://karmainsecurity.com/KIS-2026-12)). The discoverer's advisory also publishes a proof of concept and names the Roundcube logs directory as the place the web shell is written to. The fixed version stays 0.9.8.1225. A host whose panel usernames are guessable or follow the hosted domains is the one to update and check first.

## This fire's changes, word by word (git diff -U0 --word-diff=plain f218f53cb69b0c1cddd97e6c03f48dd232f86e91: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -6 +6 @@ headline: "CVE-2026-57517 — Control Web Panel: pre-auth SQLi to RCE via INTO D
… SQL injection in the userRes parameter of Control Web Panel [-(CWP, formerly CentOS Web Panel)-]{+(CWP)+} that chains via INTO DUMPFILE to a PHP web shell and[-full-] server compromise as the cwpsvc account. The {+attacker must know or correctly guess the username of a valid non-root account. A proof of concept is public. The+} fix (0.9.8.1225) shipped[-silently-] in May 2026, so any internet-facing CWP not updated since then is [-exposed; there is-]{+exposed. CCB had+} no [-confirmed in-the-wild-]{+evidence of+} exploitation [-yet, but-]{+in+} the [-pre-auth, no-interaction nature and CWP's large exposed footprint make this patch-now."-]{+wild as of 2026-07-03."+}
@@ -7,0 +8 @@ discovered_at: "2026-07-03T18:25:00Z"
{+updated_at: null+}
@@ -23,0 +25,2 @@ entities: []
{+techniques: [T1190, T1505.003]+}
{+affected_products: ["Control Web Panel"]+}
@@ -31,0 +35 @@ cves:
      {+- poc-public+}
@@ -33 +37 @@ cves:
    affected: "Control Web Panel < [-0.9.8.1225"-]{+0.9.8.1225 (the attacker needs the username of a valid non-root account)"+}
@@ -41,0 +46,4 @@ sources:
  {+- url: "https://karmainsecurity.com/KIS-2026-12"+}
{+    publisher: "Karma(In)Security (KIS-2026-12, the discoverer)"+}
{+    date: "2026-07-01"+}
{+    role: primary+}
@@ -48,2 +56,2 @@ evidence:
verification: [-single-source-national-cert-]{+single-source+}
sourcing_note: [-"Primary technical detail is CCB Belgium's own-]{+"The discoverer's+} advisory [-(national-CERT carve-out);-]{+KIS-2026-12 carries+} the [-CVE is verified on NVD and-]{+technical detail,+} the [-fix version/date is corroborated by-]{+proof of concept and+} the {+fixed version. The+} vendor [-changelog,-]{+changelog dates that release+} but [-no second independent analysis of-]{+does not mention+} the [-flaw was available in-window."-]{+flaw."+}
@@ -51 +58,0 @@ confidence: high
[-update_of: null-]
@@ -55,0 +63,3 @@ org_triage: null
{+classification:+}
{+  reliability: B+}
{+  credibility: 2+}
@@ -59,2 +69,10 @@ actions:
… insufficient for compromise: check web-accessible directories under the CWP docroot [-(CCB-]{+(the discoverer+} names the Roundcube logs directory) for planted .php web shells …
  - [-"Hunt CWP/web-server access-]{+"Search+} logs {+that record request bodies, such as a web application firewall or the database query log,+} for SQL syntax (UNION, SLEEP(), INTO DUMPFILE/OUTFILE) in the userRes POST parameter, and alert on the cwpsvc service account [-spawning shell interpreters."-]{+starting a shell. Ordinary access logs do not hold POST bodies."+}
{+updates:+}
{+  - at: "2026-12-31T07:44:21Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Exploitation has a condition the first version left out: the attacker must know or correctly guess+}
{+      the username of a valid non-root account on the instance.+}
{+    fields: [actions, affected_products, body, classification, cves, sources, sourcing_note, summary, techniques, verification]+}
@@ -64 +82,5 @@ migrated_from: null
… runs with the backend database's privileges (CWE-89, CVSS 3.1 9.8 [-`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`; CVSS 4.0 9.3).-]{+`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) ([CCB, 2026-07-03](https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)). Exploitation requires the attacker to know or correctly guess the username of a valid non-root account on the instance ([Karma(In)Security, 2026-07-01](https://karmainsecurity.com/KIS-2026-12)).+} The disclosed chain uses `INTO DUMPFILE` to blind-write an attacker-controlled … executes commands as the `cwpsvc` service account, yielding full server [-compromise.-]{+compromise ([CCB, 2026-07-03](https://ccb.belgium.be/advisories/warning-cve-2026-57517-cvss-98-blind-sql-injection-control-web-panel-lets)).+} CCB states there is no evidence of in-the-wild exploitation yet … as a high-priority risk. The vendor changelog shows 0.9.8.1225 shipped [-2026-05-06 — roughly two months-]{+2026-05-06,+} before the [-public CVE disclosure on 2026-07-01 —-]{+flaw was disclosed,+} so instances left unpatched since the silent fix remain exposed today ([Control Web Panel changelog, 2026-05-06](https://control-webpanel.com/changelog)).[-Mapped to `T1190 Exploit Public-Facing Application` for the SQLi vector and `T1505.003 Server Software Component: Web Shell` for the DUMPFILE-written shell.-] **Defender takeaway:** [-CWP has a history of becoming a mass-exploitation target once a pre-auth chain is public;-]{+the login URL carries the account name, so do not count on usernames staying secret;+} patch immediately, and because the fix does not remediate prior …

{+## Correction — 2026-12-31T07:44:21Z+}

{+Exploitation has a condition the first version left out: the attacker must … (77 words, whole in the current state above) … follow the hosted domains is the one to update and check first.+}

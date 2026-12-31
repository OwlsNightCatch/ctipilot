# review entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 7/7, evidence 1/1, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "CVE-2026-142621, Grafana SQL expressions: a Viewer or anonymous user could crash the server and possibly run code (CVSS 9.2)"
    5  headline: "Grafana: a Viewer or anonymous user could crash the server, possibly run code; update"
    6  summary: >
    7    Grafana says a race condition in SQL expressions could corrupt server memory, so that a user with the Viewer role, or an anonymous visitor where anonymous Viewer access is on, could crash Grafana and could use it to run code. SQL expressions are on by default from 13.1.0; the flaw is fixed in the 2026-12-22 releases from 12.4.18 to 13.4.1, and no exploitation is reported as of that date.
    8  discovered_at: "2026-12-23T04:28:00Z"
    9  updated_at: null
   10  event_date: "2026-12-22"
   11  run_id: 2026-12-23T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [vulnerabilities, rce, dos, patch-available]
   15  regions: [global]
   16  sectors: [technology, public-sector]
   17  entities: []
   18  techniques: [T1190, T1499.004]
   19  affected_products: ["Grafana OSS", "Grafana Enterprise"]
   20  cves:
   21    - id: CVE-2026-142621
   22      cvss: "9.2"
   23      epss: null
   24      type: memory-corruption
   25      vector: zero-click
   26      auth: post-auth
   27      status: [patch-available]
   28      affected: "from 13.1.0 by default; earlier affected versions only with the sqlExpressions toggle on"
   29      fixed: "the 2026-12-22 releases 12.4.18, 13.0.16, 13.1.13, 13.2.9, 13.3.4 and 13.4.1"
   30  sources:
        … 7 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 31-58
   59  closed_sources: []
   60  evidence:
        … 1 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 61-62
   63  verification: single-source
   64  sourcing_note: >
   65    Grafana's own advisory and release notes, the vendor speaking for its own product.
   66  confidence: high
   67  references: []
   68  deep_dive: false
   69  deep_dive_category: null
   70  org_triage: null
   71  classification:
   72    reliability: A
   73    credibility: 2
   74  watchlist_hit: false
   75  actions:
   76    - "Update Grafana to the security release of 2026-12-22 on your release line, and until then disable the sqlExpressions feature toggle, first on instances that allow anonymous Viewer access."
   77  updates:
   78    - at: "2026-12-27T15:02:57Z"
   79      run_id: 2026-12-27T1406Z-audit
   80      type: improvement
   81      internal: true
   82      summary: >
   83        The exposure line names earlier affected versions instead of any earlier version.
   84      fields: [body]
   85  migrated_from: null
   86  ---
   87  A race condition in Grafana's SQL expressions feature could corrupt server memory: a user with the Viewer role, or an anonymous visitor where anonymous access with the Viewer role is enabled, could submit a crafted expression using a recursive common table expression in a grouped query, which could crash the server and could be used to run code as the Grafana process ([Grafana Labs, 2026-12-22](https://grafana.com/security/security-advisories/cve-2026-142621)). SQL expressions are enabled by default from Grafana 13.1.0; earlier affected versions are vulnerable only with the `sqlExpressions` feature toggle on, and disabling the toggle prevents the issue ([Grafana Labs, 2026-12-22](https://grafana.com/security/security-advisories/cve-2026-142621)). The fix is in the release notes of [12.4.18](https://github.com/grafana/grafana/releases/tag/v12.4.18), [13.0.16](https://github.com/grafana/grafana/releases/tag/v13.0.16), [13.1.13](https://github.com/grafana/grafana/releases/tag/v13.1.13), [13.2.9](https://github.com/grafana/grafana/releases/tag/v13.2.9), [13.3.4](https://github.com/grafana/grafana/releases/tag/v13.3.4) and [13.4.1](https://github.com/grafana/grafana/releases/tag/v13.4.1) (all 2026-12-22).
   88  
   89  **Exposure:** a Grafana server at 13.1.0 or later below its fixed build, or an earlier affected version with the toggle on; an instance that lets anonymous visitors view is reachable without an account ([Grafana Labs, 2026-12-22](https://grafana.com/security/security-advisories/cve-2026-142621)).
   90  
   91  **Detection:** unexpected Grafana process crashes or restarts, and query or access logs showing SQL expression requests from anonymous or Viewer sessions; process-creation telemetry for children of the Grafana service that it never spawns in normal use.
   92  
   93  **Defender takeaway:** update now, or switch the toggle off, with anonymous-access dashboards first ([Grafana Labs, 2026-12-22](https://grafana.com/security/security-advisories/cve-2026-142621)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -77 +77,8 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T15:02:57Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The exposure line names earlier affected versions instead of any earlier version.+}
{+    fields: [body]+}
@@ -82 +89 @@ A race condition in Grafana's SQL expressions feature could corrupt server memor
… 13.1.0 or later below its fixed build, or an earlier [-one-]{+affected version+} with the toggle on; an instance that lets anonymous visitors …

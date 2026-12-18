# review entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md against a34395d0dccc3a5acd60aab2b8928286e7ff39fe for 2026-12-18T0355Z-intel: current state and every change whole; collapsed: sources 1/2, evidence 1/2, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Drupal core SA-CORE-2026-020, CVE-2026-154269: JSON:API does not sufficiently check access to restricted data, Drupal says it is exploited"
    5  headline: "Drupal says CVE-2026-154269 in core JSON:API is exploited; update to 12.0.1, 11.5.1, 11.4.15 or 10.6.24"
    6  summary: >
    7    Drupal's Critical security advisory SA-CORE-2026-020 of 2026-12-16 says the core JSON:API module does not sufficiently check access to restricted data and values and that the issue is being exploited in the wild. Sites without JSON:API are not vulnerable; the fixed releases are 12.0.1, 11.5.1, 11.4.15 and, although Drupal 10 is end of life, 10.6.24, and Drupal Steward blocks only some known attack vectors.
    8  discovered_at: "2026-12-17T04:27:30Z"
    9  updated_at: null
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-17T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [vulnerabilities, info-disclosure, actively-exploited, patch-available, cisa-kev]
   15  regions: [global]
   16  sectors: [public-sector]
   17  entities: ["product:drupal-core"]
   18  techniques: [T1190]
   19  affected_products: ["Drupal Core"]
   20  cves:
   21    - id: CVE-2026-154269
   22      cvss: null
   23      epss: null
   24      type: info-disclosure
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, patch-available, cisa-kev]
   28      affected: "Drupal core with the JSON:API module: before 10.6.24, 11.0.0 up to before 11.4.15, 11.5.0 up to before 11.5.1, 12.0.0 up to before 12.0.1"
   29      fixed: "10.6.24, 11.4.15, 11.5.1, 12.0.1"
   30  sources:
        … 1 sources record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 31-34
   35    - url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   36      publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"
   37      date: "2026-12-17"
   38      role: corroborating
   39  closed_sources: []
   40  evidence:
        … 1 evidence record(s) unchanged since a34395d0dccc3a5acd60aab2b8928286e7ff39fe, lines 41-43
   44    - quote: "Drupal Core Missing Authorization Vulnerability"
   45      publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"
   46      source_url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   47  verification: multi-source
   48  sourcing_note: >
   49    The Drupal Security Team states the exploitation for its own product and CISA's KEV listing of 2026-12-17 corroborates it; no independent report, actor or victim was found, and the advisory carries no CVSS score.
   50  confidence: medium
   51  references: ["2026-11-18/drupal-core-critical-release-2026-11-18-psa-2026-11-16"]
   52  deep_dive: false
   53  deep_dive_category: null
   54  org_triage: null
   55  classification:
   56    reliability: A
   57    credibility: 2
   58  watchlist_hit: false
   59  actions:
   60    - "Update every Drupal site that has the JSON:API module installed to 12.0.1, 11.5.1, 11.4.15 or 10.6.24 now, or uninstall JSON:API until it can update, because Drupal says the flaw is exploited and Steward does not block every vector."
   61  updates:
   62    - at: "2026-12-18T04:47:00Z"
   63      run_id: 2026-12-18T0355Z-intel
   64      type: update
   65      internal: true
   66      summary: >
   67        CISA lists CVE-2026-154269 in its Known Exploited Vulnerabilities catalog, which the CVE status now
   68        records.
   69      fields: [cves, evidence, sources, sourcing_note, tags, verification]
   70  migrated_from: null
   71  ---
   72  
   73  Drupal's security advisory SA-CORE-2026-020, rated Critical and published on 2026-12-16, says the core JSON:API module does not sufficiently check access to restricted data and values ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). The advisory states that the issue is being exploited in the wild ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). It names no actor, victim or attack chain, and the advisory page carries no CVSS score. The affected ranges are before 10.6.24, 11.0.0 up to before 11.4.15, 11.5.0 up to before 11.5.1 and 12.0.0 up to before 12.0.1 ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 10 is end of life and normally receives no security updates, but Drupal provides 10.6.24 because of the potential severity, and Drupal 11.3.x and below are end of life without security coverage ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   74  
   75  **Exposure:** a site is affected only if the JSON:API module is installed; sites without it are not vulnerable ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Sites that use another web services module such as GraphQL should install that module's latest security updates as well ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   76  
   77  **Detection:** web-server access logs for requests to the site's JSON:API endpoints from clients that do not normally use them, and what those responses returned; Drupal publishes no indicators and says sensitive data may be exposed even behind Drupal Steward, so a site that ran a vulnerable release with JSON:API installed should review what its restricted content types and fields exposed after the update ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   78  
   79  **Defender takeaway:** update every Drupal site that has JSON:API to a fixed release today, or uninstall JSON:API where it cannot update immediately, as Drupal says sites may; Drupal Steward blocks some but not all known attack vectors, so Drupal says sensitive data may be exposed even on sites behind it ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 11.3.x and below, which receive no security coverage, have no fixed release in the advisory.

## This fire's changes, word by word (git diff -U0 --word-diff=plain a34395d0dccc3a5acd60aab2b8928286e7ff39fe: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -14 +14 @@ immediate_action: null
tags: [vulnerabilities, info-disclosure, actively-exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -27 +27 @@ cves:
    status: [exploited, [-patch-available]-]{+patch-available, cisa-kev]+}
@@ -34,0 +35,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"+}
{+    date: "2026-12-17"+}
{+    role: corroborating+}
@@ -40 +44,4 @@ evidence:
  {+- quote: "Drupal Core Missing Authorization Vulnerability"+}
{+    publisher: "CISA (alert: CISA Adds Three Known Exploited Vulnerabilities to Catalog)"+}
{+    source_url: "https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
verification: [-single-source-]{+multi-source+}
@@ -42 +49 @@ sourcing_note: >
  The Drupal Security Team states the exploitation for its own [-product;-]{+product and CISA's KEV listing of 2026-12-17 corroborates it;+} no independent report, actor or victim was found, and the …
@@ -54 +61,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-18T04:47:00Z"+}
{+    run_id: 2026-12-18T0355Z-intel+}
{+    type: update+}
{+    internal: true+}
{+    summary: >+}
{+      CISA lists CVE-2026-154269 in its Known Exploited Vulnerabilities catalog, which the CVE status now+}
{+      records.+}
{+    fields: [cves, evidence, sources, sourcing_note, tags, verification]+}

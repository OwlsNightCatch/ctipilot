# review entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 3/3, updates 2/3, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: vulnerability
    4  title: "Drupal core SA-CORE-2026-020, CVE-2026-154269: JSON:API does not sufficiently check access to restricted data, Drupal says it is exploited"
    5  headline: "Drupal says CVE-2026-154269 in core JSON:API is exploited; update to 12.0.1, 11.5.1, 11.4.15 or 10.6.24"
    6  summary: >
    7    Drupal's Critical security advisory SA-CORE-2026-020 of 2026-12-16 says the core JSON:API module does not sufficiently check access to restricted data and values and that the issue is being exploited in the wild. Sites without JSON:API are not vulnerable; the fixed releases are 12.0.1, 11.5.1, 11.4.15 and, although Drupal 10 is end of life, 10.6.24, and Drupal Steward blocks only some known attack vectors. A follow-up notice of 2026-12-21 reports increased exploitation and warns that updating does not protect data already stolen.
    8  discovered_at: "2026-12-17T04:27:30Z"
    9  updated_at: "2026-12-22T04:35:02Z"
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
        … 3 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 31-42
   43  closed_sources: []
   44  evidence:
        … 3 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 45-53
   54  verification: multi-source
   55  sourcing_note: >
   56    The Drupal Security Team states the exploitation for its own product and repeats it in a 2026-12-21 notice, and CISA's KEV listing of 2026-12-17 corroborates it; no independent report, actor or victim was found, and the advisory carries no CVSS score.
   57  confidence: medium
   58  references: ["2026-11-18/drupal-core-critical-release-2026-11-18-psa-2026-11-16"]
   59  deep_dive: false
   60  deep_dive_category: null
   61  org_triage: null
   62  classification:
   63    reliability: A
   64    credibility: 2
   65  watchlist_hit: false
   66  actions:
   67    - "Update every Drupal site that has the JSON:API module installed to 12.0.1, 11.5.1, 11.4.15 or 10.6.24 now, or uninstall JSON:API until it can update, then on each site that ran a vulnerable release with a web services module enabled check the logs for exposed secret data and, where there is any, rotate the secrets and API keys stored in site content or configuration, config overrides included."
   68  updates:
   69  … 2026-12-18T04:47:00Z update internal: CISA lists CVE-2026-154269 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
   77  … 2026-12-22T04:35:02Z update: Drupal's Security Team reports increased exploitation of SA-CORE-2026-020 in a 2026-12-21 notice, says sites with JSON:API or GraphQL enabled that have not updated should assume they may have been targeted, warns that updating does not protect data already compromised or stolen, and tells those sites to review which config entities their endpoints expose.
   86    - at: "2026-12-27T15:05:03Z"
   87      run_id: 2026-12-27T1406Z-audit
   88      type: correction
   89      summary: >
   90        Drupal 10 has a fix: the advisory ships 10.6.24, and its sentence that "Drupal 11.3.x and below are
   91        end-of-life" stands under its Drupal 11 releases.
   92      fields: [body]
   93  migrated_from: null
   94  ---
   95  
   96  Drupal's security advisory SA-CORE-2026-020, rated Critical and published on 2026-12-16, says the core JSON:API module does not sufficiently check access to restricted data and values ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). The advisory states that the issue is being exploited in the wild ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). It names no actor, victim or attack chain, and the advisory page carries no CVSS score. The affected ranges are before 10.6.24, 11.0.0 up to before 11.4.15, 11.5.0 up to before 11.5.1 and 12.0.0 up to before 12.0.1 ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 10 is end of life and normally receives no security updates, but Drupal provides 10.6.24 because of the potential severity, and Drupal 11.3.x and below are end of life without security coverage ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   97  
   98  **Exposure:** a site is affected only if the JSON:API module is installed; sites without it are not vulnerable ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Sites that use another web services module such as GraphQL should install that module's latest security updates as well ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   99  
  100  **Detection:** web-server access logs for requests to the site's JSON:API endpoints from clients that do not normally use them, and what those responses returned; Drupal publishes no indicators and says sensitive data may be exposed even behind Drupal Steward ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)), and its 2026-12-21 notice tells a site that ran a vulnerable release with a web services module enabled to check its logs for exposed secret data after the update, config entities and config overrides made available to JSON:API or another web services module included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).
  101  
  102  **Defender takeaway:** update every Drupal site that has JSON:API to a fixed release today, or uninstall JSON:API where it cannot update immediately, as Drupal says sites may; Drupal Steward blocks some but not all known attack vectors, so Drupal says sensitive data may be exposed even on sites behind it ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 11.0 to 11.3 receive no security coverage and get no fixed release of their own, while Drupal 10 is fixed in 10.6.24. Drupal's follow-up notice says updating does not protect data already compromised or stolen, so where the logs show exposed secret data rotate the secrets and API keys stored in site content or configuration, and restrict JSON:API access to what needs it, especially without authentication ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).
  103  
  104  ## Update — 2026-12-22T04:35:02Z   … unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, 80 words, lines 104-109
  110  ## Correction — 2026-12-27T15:05:03Z
  111  
  112  Drupal 10 has a fix: the advisory ships 10.6.24, and its sentence that "Drupal 11.3.x and below are end-of-life" stands under its Drupal 11 releases ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). The takeaway had read as if every release below 11.3 were without one.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -85,0 +86,7 @@ updates:
  {+- at: "2026-12-27T15:05:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: correction+}
{+    summary: >+}
{+      Drupal 10 has a fix: the advisory ships 10.6.24, and its sentence that "Drupal 11.3.x and below are+}
{+      end-of-life" stands under its Drupal 11 releases.+}
{+    fields: [body]+}
@@ -95 +102 @@ Drupal's security advisory SA-CORE-2026-020, rated Critical and published on 202
… even on sites behind it ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal [-11.3.x and below, which-]{+11.0 to 11.3+} receive no security [-coverage, have-]{+coverage and get+} no fixed release {+of their own, while Drupal 10 is fixed+} in [-the advisory.-]{+10.6.24.+} Drupal's follow-up notice says updating does not protect data already …
@@ -101,0 +109,4 @@ It also tells those sites to review which config entities their JSON:API or Grap

{+## Correction — 2026-12-27T15:05:03Z+}

{+Drupal 10 has a fix: the advisory ships 10.6.24, and its sentence … (42 words, whole in the current state above) … takeaway had read as if every release below 11.3 were without one.+}

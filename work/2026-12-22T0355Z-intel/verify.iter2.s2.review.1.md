# review entries/2026-12-17/drupal-core-sa-core-2026-020-cve-2026-154269-json-api-access.md against f4add72788d54d7b2c2b1415ce3bb1ea2b4e7013 for 2026-12-22T0355Z-intel: current state and every change whole; collapsed: sources 2/3, evidence 2/3, updates 1/2, sections 0/1 (Read the file at those lines for any of them)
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
        … 2 sources record(s) unchanged since f4add72788d54d7b2c2b1415ce3bb1ea2b4e7013, lines 31-38
   39    - url: "https://www.drupal.org/psa-2026-12-21"
   40      publisher: "Drupal Security Team (PSA-2026-12-21)"
   41      date: "2026-12-21"
   42      role: corroborating
   43  closed_sources: []
   44  evidence:
        … 2 evidence record(s) unchanged since f4add72788d54d7b2c2b1415ce3bb1ea2b4e7013, lines 45-50
   51    - quote: "Simply updating Drupal will not protect data that may already have been compromised or stolen."
   52      publisher: "Drupal Security Team (PSA-2026-12-21)"
   53      source_url: "https://www.drupal.org/psa-2026-12-21"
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
   67    - "Update every Drupal site that has the JSON:API module installed to 12.0.1, 11.5.1, 11.4.15 or 10.6.24 now, or uninstall JSON:API until it can update, then on each site that ran a vulnerable release with a web services module enabled check the logs for exposed secret data and rotate the secrets and API keys stored in site content or configuration, config overrides included."
   68  updates:
   69  … 2026-12-18T04:47:00Z update internal: CISA lists CVE-2026-154269 in its Known Exploited Vulnerabilities catalog, which the CVE status now records.
   77    - at: "2026-12-22T04:35:02Z"
   78      run_id: 2026-12-22T0355Z-intel
   79      type: update
   80      summary: >
   81        Drupal's Security Team reports increased exploitation of SA-CORE-2026-020 in a 2026-12-21 notice,
   82        says sites with JSON:API or GraphQL enabled that have not updated should assume they may have been
   83        targeted, and warns that updating does not protect data already compromised or stolen, so exposed
   84        secrets need rotating.
   85      fields: [actions, body, evidence, sources, sourcing_note, summary]
   86  migrated_from: null
   87  ---
   88  
   89  Drupal's security advisory SA-CORE-2026-020, rated Critical and published on 2026-12-16, says the core JSON:API module does not sufficiently check access to restricted data and values ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). The advisory states that the issue is being exploited in the wild ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). It names no actor, victim or attack chain, and the advisory page carries no CVSS score. The affected ranges are before 10.6.24, 11.0.0 up to before 11.4.15, 11.5.0 up to before 11.5.1 and 12.0.0 up to before 12.0.1 ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 10 is end of life and normally receives no security updates, but Drupal provides 10.6.24 because of the potential severity, and Drupal 11.3.x and below are end of life without security coverage ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   90  
   91  **Exposure:** a site is affected only if the JSON:API module is installed; sites without it are not vulnerable ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Sites that use another web services module such as GraphQL should install that module's latest security updates as well ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)).
   92  
   93  **Detection:** web-server access logs for requests to the site's JSON:API endpoints from clients that do not normally use them, and what those responses returned; Drupal publishes no indicators and says sensitive data may be exposed even behind Drupal Steward ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)), and its 2026-12-21 notice tells a site that ran a vulnerable release with a web services module enabled to check its logs for exposed secret data after the update, config entities and config overrides made available to JSON:API or another web services module included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).
   94  
   95  **Defender takeaway:** update every Drupal site that has JSON:API to a fixed release today, or uninstall JSON:API where it cannot update immediately, as Drupal says sites may; Drupal Steward blocks some but not all known attack vectors, so Drupal says sensitive data may be exposed even on sites behind it ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 11.3.x and below, which receive no security coverage, have no fixed release in the advisory. Drupal's follow-up notice says updating does not protect data already compromised or stolen, so where the logs show exposed secret data rotate the secrets and API keys stored in site content or configuration, and restrict JSON:API access to what needs it, especially without authentication ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).
   96  
   97  ## Update — 2026-12-22T04:35:02Z
   98  
   99  Drupal's Security Team says in a follow-up notice of 2026-12-21 that it has been notified of increased exploits in the wild for SA-CORE-2026-020, and that a site with the JSON:API or GraphQL modules enabled that has not updated should assume it may have been targeted ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)). The notice states that "Simply updating Drupal will not protect data that may already have been compromised or stolen"; secrets that could have been exposed include config entities made available to JSON:API or another web services module, config overrides included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).
  100  
  101  It tells sites with a web services module enabled to check their site logs for secret data that may have been exposed and, if so, to rotate secrets or API keys stored in site content or configuration, and to review which config entities their JSON:API or GraphQL endpoints expose, restricting access to anything that does not need to be reachable, especially without authentication ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain f4add72788d54d7b2c2b1415ce3bb1ea2b4e7013: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
… 10.6.24, and Drupal Steward blocks only some known attack vectors. {+A follow-up notice of 2026-12-21 reports increased exploitation and warns that updating does not protect data already stolen.+}
@@ -9 +9 @@ discovered_at: "2026-12-17T04:27:30Z"
updated_at: [-null-]{+"2026-12-22T04:35:02Z"+}
@@ -38,0 +39,4 @@ sources:
  {+- url: "https://www.drupal.org/psa-2026-12-21"+}
{+    publisher: "Drupal Security Team (PSA-2026-12-21)"+}
{+    date: "2026-12-21"+}
{+    role: corroborating+}
@@ -46,0 +51,3 @@ evidence:
  {+- quote: "Simply updating Drupal will not protect data that may already have been compromised or stolen."+}
{+    publisher: "Drupal Security Team (PSA-2026-12-21)"+}
{+    source_url: "https://www.drupal.org/psa-2026-12-21"+}
@@ -49 +56 @@ sourcing_note: >
… Security Team states the exploitation for its own product and {+repeats it in a 2026-12-21 notice, and+} CISA's KEV listing of 2026-12-17 corroborates it; no independent report, …
@@ -60 +67 @@ actions:
… or 10.6.24 now, or uninstall JSON:API until it can update, [-because Drupal says-]{+then on each site that ran a vulnerable release with a web services module enabled check+} the [-flaw is exploited-]{+logs for exposed secret data+} and [-Steward does not block every vector."-]{+rotate the secrets and API keys stored in site content or configuration, config overrides included."+}
@@ -69,0 +77,9 @@ updates:
  {+- at: "2026-12-22T04:35:02Z"+}
{+    run_id: 2026-12-22T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Drupal's Security Team reports increased exploitation of SA-CORE-2026-020 in a 2026-12-21 notice,+}
{+      says sites with JSON:API or GraphQL enabled that have not updated should assume they may have been+}
{+      targeted, and warns that updating does not protect data already compromised or stolen, so exposed+}
{+      secrets need rotating.+}
{+    fields: [actions, body, evidence, sources, sourcing_note, summary]+}
@@ -77 +93,7 @@ Drupal's security advisory SA-CORE-2026-020, rated Critical and published on 202
… and says sensitive data may be exposed even behind Drupal [-Steward, so-]{+Steward ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)), and its 2026-12-21 notice tells+} a site that ran a vulnerable release with [-JSON:API installed should review what-]{+a web services module enabled to check+} its [-restricted content types and fields-]{+logs for+} exposed {+secret data+} after the {+update, config entities and config overrides made available to JSON:API or another web services module included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).+}

{+**Defender takeaway:** update every Drupal site that has JSON:API to a fixed release today, or uninstall JSON:API where it cannot+} update {+immediately, as Drupal says sites may; Drupal Steward blocks some but not all known attack vectors, so Drupal says sensitive data may be exposed even on sites behind it+} ([Drupal Security Team, 2026-12-16](https://www.drupal.org/sa-core-2026-020)). {+Drupal 11.3.x and below, which receive no security coverage, have no fixed … (64 words, whole in the current state above) … access to what needs it, especially without authentication ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).+}

{+## Update — 2026-12-22T04:35:02Z+}

{+Drupal's Security Team says in a follow-up notice of 2026-12-21 that it … (93 words, whole in the current state above) … or another web services module, config overrides included ([Drupal Security Team, 2026-12-21](https://www.drupal.org/psa-2026-12-21)).+}
@@ -79 +101 @@ Drupal's security advisory SA-CORE-2026-020, rated Critical and published on 202
[-**Defender takeaway:** update every Drupal-]{+It tells sites with a web services module enabled to check their+} site {+logs for secret data+} that [-has JSON:API-]{+may have been exposed and, if so,+} to [-a fixed release today,-]{+rotate secrets+} or [-uninstall-]{+API keys stored in site content or configuration, and to review which config entities their+} JSON:API [-where it cannot update immediately, as Drupal says sites may; Drupal Steward blocks some but-]{+or GraphQL endpoints expose, restricting access to anything that does+} not [-all known attack vectors, so Drupal says sensitive data may-]{+need to+} be [-exposed even on sites behind it-]{+reachable, especially without authentication+} ([Drupal Security Team, [-2026-12-16](https://www.drupal.org/sa-core-2026-020)). Drupal 11.3.x and below, which receive no security coverage, have no fixed release in the advisory.-]{+2026-12-21](https://www.drupal.org/psa-2026-12-21)).+}

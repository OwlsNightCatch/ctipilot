# review entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md against 08fbd88231e9971af78932bea5c00a5e5298f9f9 for 2026-12-06T1406Z-audit: current state and every change whole; collapsed: evidence 5/5, updates 1/2, sections 1/2 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Azure API Management Classic CVE-2026-139934: secrets exposed and exploited, Microsoft says exposed instances rotate; NSM names Equinor and Skagerak (CVSS 9.8)"
    5  headline: "Azure APIM Classic CVE-2026-139934 exploited, secrets exposed; NSM: rotate every secret, Microsoft: on exposed instances"
    6  summary: >
    7    Norway's NSM said on 2026-11-20 that an unknown actor actively went after access tokens, secrets and named values in Azure API Management, that Equinor and Skagerak Energi are among the organisations hit, and that other sectors and countries are affected. Microsoft's security-guide record of 2026-12-03 assigns CVE-2026-139934 (CVSS 3.1 9.8), marks it exploited, says the platform was remediated on 2026-11-19 and that this does not invalidate exposed credentials, and tells Classic-tier customers with exposed instances to rotate APIM secrets and the Key Vault secrets it references; v2 and Consumption tiers are not affected.
    8  discovered_at: "2026-11-24T04:32:00Z"
    9  updated_at: "2026-12-04T04:29:08Z"
   10  event_date: "2026-11-17"
   11  run_id: 2026-11-24T0355Z-intel
   12  priority: high
   13  immediate_action: null
   14  tags: [cloud, actively-exploited, cisa-kev, data-breach]
   15  regions: [global, nordics]
   16  sectors: [energy, technology]
   17  entities: ["incident:azure-api-management-classic-secrets-exposure-2026-11"]
   18  techniques: [T1190, T1528, T1552]
   19  affected_products: ["Azure API Management"]
   20  cves:
   21    - id: CVE-2026-139934
   22      cvss: "9.8"
   23      epss: null
   24      type: priv-esc
   25      vector: zero-click
   26      auth: pre-auth
   27      status: [exploited, cisa-kev]
   28      affected: "Azure API Management Classic tiers (Developer, Basic, Standard, Premium) that do not follow Microsoft's documented security guidance; v2 and Consumption tiers are not affected"
   29      fixed: "platform remediated by Microsoft on 2026-11-19, no update to install; previously exposed credentials must be rotated"
   30  sources:
   31    - url: "https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management"
   32      publisher: "Nasjonal sikkerhetsmyndighet (NSM, Norway)"
   33      date: "2026-11-20"
   34      role: primary
   35    - url: "https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog"
   36      publisher: "CISA"
   37      date: "2026-12-04"
   38      role: corroborating
   39    - url: "https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/"
   40      publisher: "SecurityWeek"
   41      date: "2026-11-23"
   42      role: corroborating
   43    - url: "https://www.equinor.com/news/20261711-equinor-detected-cyber-attack"
   44      publisher: "Equinor"
   45      date: "2026-11-17"
   46      role: corroborating
   47    - url: "https://www.skagerakenergi.no/presse/pressemeldinger/skagerak-energi-utsatt-for-forsok-pa-cyberangrep"
   48      publisher: "Skagerak Energi"
   49      date: "2026-11-18"
   50      role: corroborating
   51    - url: "https://anderskristiansen.com/post/2026/apim-legacy-access/"
   52      publisher: "Anders Kristiansen (independent practitioner)"
   53      date: "2026-11-21"
   54      role: corroborating
   55    - url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934"
   56      publisher: "Microsoft Security Update Guide (CVE-2026-139934)"
   57      date: "2026-12-03"
   58      role: corroborating
   59  closed_sources: []
   60  evidence:
        … 5 evidence record(s) unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, lines 61-78
   79  verification: multi-source
   80  sourcing_note: >
   81    NSM, the Norwegian national authority, states the exploitation, the victims and the remediation, and Microsoft's own security-guide record of 2026-12-03 confirms the exploitation, the scope and the remediation date. Equinor and Skagerak Energi describe their own incidents without naming Azure API Management; that link comes from NSM and SecurityWeek.
   82  confidence: high
   83  references: []
   84  deep_dive: false
   85  deep_dive_category: null
   86  org_triage: null
   87  classification:
   88    reliability: A
   89    credibility: 2
   90  watchlist_hit: false
   91  actions:
   92    - "On every Azure API Management Classic instance (Developer, Basic, Standard, Premium), read Azure Service Health notification MZK9-GH0 for exposure and rotate every named value, backend credential, identity-provider client secret, subscription key and token the instance held, plus the Key Vault secrets it references, unless they were already rotated after that notification, then review Activity, gateway, Key Vault and service-principal sign-in logs for use of the old values."
   93  updates:
   94  … 2026-12-04T04:29:08Z update: Microsoft's security-guide record of 2026-12-03 assigns CVE-2026-139934 (CVSS 3.1 9.8) to the Classic-tier secrets exposure, marks it exploited and says the platform fix of 2026-11-19 does not invalidate exposed credentials, so customers with exposed instances must rotate APIM secrets and the Key Vault secrets it references.
  103    - at: "2026-12-06T14:55:44Z"
  104      run_id: 2026-12-06T1406Z-audit
  105      type: improvement
  106      summary: >
  107        The affected scope now carries the bound Microsoft's notice states, as SecurityWeek reports it:
  108        Classic-tier instances that do not follow Microsoft's documented security guidance, with v2 tiers
  109        unaffected. CISA added CVE-2026-139934 to its Known Exploited Vulnerabilities catalogue on
  110        2026-12-04.
  111      fields: [body, cves, sources, tags]
  112  migrated_from: null
  113  ---
  114  
  115  Norway's National Security Authority (NSM) said on 2026-11-20, in a post updated on 2026-11-23, that an unknown actor has actively gone after access tokens, secrets and named values in Azure API Management (APIM), that Equinor and Skagerak Energi are among the organisations hit, and that the flaw also affects several sectors in Norway and beyond its borders (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)). NSM says it is still uncertain how widely the flaw has been and is being exploited, and that it has no indication so far that compromises or attempts have affected deliveries at Norwegian organisations (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)).
  116  
  117  A customer's copy of Microsoft's notice, reported by SecurityWeek, says Microsoft discovered the issue on 2026-11-18 and closed the access path the next day, and that an unauthorized party could have used it to reach secrets in Azure API Management Classic instances before Microsoft identified the issue; exposed data can include secrets stored as named values, client secrets for identity providers, subscription keys and tokens for APIM's direct management APIs; Classic instances that do not follow Microsoft's documented security guidance are affected, v2 tiers are not ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)). Equinor reported its attack on 2026-11-17 and said on 2026-11-20 that it had been stopped ([Equinor, 2026-11-17](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack)); Skagerak Energi reported a possible attempted attack on 2026-11-18 and said operations were not affected ([Skagerak Energi, 2026-11-18](https://www.skagerakenergi.no/presse/pressemeldinger/skagerak-energi-utsatt-for-forsok-pa-cyberangrep)). Microsoft's security-guide record for CVE-2026-139934 rates it Critical (CVSS 3.1 9.8), marks it exploited, and says an unauthorized attacker could send crafted network requests to a Classic instance and perform administrative operations, including secrets management ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). Microsoft says it remediated the platform on 2026-11-19, which does not invalidate previously exposed credentials ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)); the record names no actor.
  118  
  119  NSM tells every APIM user to assume that secrets and named values are exposed and to rotate all tokens and secrets, to map what sits behind each instance to judge the potential scope, and to check whether the instance has been updated (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)).
  120  
  121  **Exposure:** NSM's guide reads the RuntimeVersion from the gateway's internal-status page: 0.52.x is patched from build 31936, 0.53.x from build 31938, lower numbers are still vulnerable, and patterns such as 0.53.4608.0 are v2 or Consumption tier and not vulnerable; an organisation whose instance is not updated is asked to contact the vendor (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)).
  122  
  123  **Detection:** an independent practitioner's hunting map, which is not a confirmed attack chain, points to the Azure Activity log for secret-list requests and configuration changes, APIM gateway logs for newly seen subscription identifiers and tracing requests, developer-portal audit logs to see whether an unused portal is in use, Entra service-principal sign-ins for use of the app credentials APIM held, Key Vault audit logs for reads of the secrets APIM references, and Microsoft Graph activity logs; calls to the retired direct Management API do not appear in the Activity log ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).
  124  
  125  **Defender takeaway:** patching is not the end: NSM says to treat every APIM instance's secrets and named values as exposed ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)), while Microsoft limits rotation to exposed Classic instances, not v2 or Consumption tiers ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)); on the Classic instances rotate them all and then hunt for their use; the practitioner guide also advises switching off the retired direct Management API and closing an unused developer portal ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).
  126  
  127  ## Update — 2026-12-04T04:29:08Z   … unchanged since 08fbd88231e9971af78932bea5c00a5e5298f9f9, 170 words, lines 127-130
  131  ## Improvement — 2026-12-06T14:55:44Z
  132  
  133  Microsoft's notice, as SecurityWeek reports it, bounds the exposure: the affected instances are those on the Classic tiers that do not follow Microsoft's documented security guidance, and instances on the v2 tiers are not affected ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)). CISA added CVE-2026-139934 to its Known Exploited Vulnerabilities catalogue on 2026-12-04 ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 08fbd88231e9971af78932bea5c00a5e5298f9f9: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -14 +14 @@ immediate_action: null
tags: [cloud, actively-exploited, {+cisa-kev,+} data-breach]
@@ -27,2 +27,2 @@ cves:
    status: [-[exploited]-]{+[exploited, cisa-kev]+}
    affected: "Azure API Management Classic tiers (Developer, Basic, Standard, [-Premium);-]{+Premium) that do not follow Microsoft's documented security guidance;+} v2 and Consumption tiers are not affected"
@@ -34,0 +35,4 @@ sources:
  {+- url: "https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog"+}
{+    publisher: "CISA"+}
{+    date: "2026-12-04"+}
{+    role: corroborating+}
@@ -98,0 +103,9 @@ updates:
  {+- at: "2026-12-06T14:55:44Z"+}
{+    run_id: 2026-12-06T1406Z-audit+}
{+    type: improvement+}
{+    summary: >+}
{+      The affected scope now carries the bound Microsoft's notice states, as SecurityWeek reports it:+}
{+      Classic-tier instances that do not follow Microsoft's documented security guidance, with v2 tiers+}
{+      unaffected. CISA added CVE-2026-139934 to its Known Exploited Vulnerabilities catalogue on+}
{+      2026-12-04.+}
{+    fields: [body, cves, sources, tags]+}
@@ -104 +117 @@ Norway's National Security Authority (NSM) said on 2026-11-20, in a post updated
A customer's copy of Microsoft's notice, reported by SecurityWeek, says Microsoft discovered the issue on 2026-11-18 and closed the access path the next day, and that an unauthorized party could have used it to reach secrets[-stored-] in Azure API Management Classic instances before Microsoft identified the issue; exposed data can include secrets stored as named values, client secrets for identity providers, subscription keys and tokens for APIM's direct management [-APIs, and-]{+APIs; Classic+} instances [-on the-]{+that do not follow Microsoft's documented security guidance are affected,+} v2 tiers are not[-affected-] ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)). Equinor reported its attack on 2026-11-17 and said on 2026-11-20 that it had been stopped ([Equinor, 2026-11-17](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack)); Skagerak Energi reported a possible attempted attack on 2026-11-18 and said operations were not affected ([Skagerak Energi, 2026-11-18](https://www.skagerakenergi.no/presse/pressemeldinger/skagerak-energi-utsatt-for-forsok-pa-cyberangrep)). Microsoft's security-guide record for CVE-2026-139934 rates it Critical (CVSS 3.1 9.8), marks it exploited, and says an unauthorized attacker could send crafted network requests to a Classic instance and perform administrative operations, including secrets management ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). Microsoft says it remediated the platform on 2026-11-19, which does not invalidate previously exposed credentials ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)); the record names no actor.
@@ -116,0 +130,4 @@ Microsoft's Security Update Guide record for CVE-2026-139934, released 2026-12-0

{+## Improvement — 2026-12-06T14:55:44Z+}

{+Microsoft's notice, as SecurityWeek reports it, bounds the exposure: the affected instances are those on the Classic tiers that do not follow Microsoft's documented security guidance, and instances on the v2 tiers are not affected ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)). CISA added CVE-2026-139934 to its Known Exploited Vulnerabilities catalogue on 2026-12-04 ([CISA, 2026-12-04](https://www.cisa.gov/news-events/alerts/2026/12/04/cisa-adds-three-known-exploited-vulnerabilities-catalog)).+}

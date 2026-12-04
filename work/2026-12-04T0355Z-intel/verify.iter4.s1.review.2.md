# review entries/2026-11-24/azure-api-management-classic-secrets-exposed-nsm-advisory.md against 093c17e266d85f8157633cd605589fa7e0c045ad for 2026-12-04T0355Z-intel: current state and every change whole; collapsed: evidence 4/5, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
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
   14  tags: [cloud, actively-exploited, data-breach]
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
   27      status: [exploited]
   28      affected: "Azure API Management Classic tiers (Developer, Basic, Standard, Premium); v2 and Consumption tiers are not affected"
   29      fixed: "platform remediated by Microsoft on 2026-11-19, no update to install; previously exposed credentials must be rotated"
   30  sources:
   31    - url: "https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management"
   32      publisher: "Nasjonal sikkerhetsmyndighet (NSM, Norway)"
   33      date: "2026-11-20"
   34      role: primary
   35    - url: "https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/"
   36      publisher: "SecurityWeek"
   37      date: "2026-11-23"
   38      role: corroborating
   39    - url: "https://www.equinor.com/news/20261711-equinor-detected-cyber-attack"
   40      publisher: "Equinor"
   41      date: "2026-11-17"
   42      role: corroborating
   43    - url: "https://www.skagerakenergi.no/presse/pressemeldinger/skagerak-energi-utsatt-for-forsok-pa-cyberangrep"
   44      publisher: "Skagerak Energi"
   45      date: "2026-11-18"
   46      role: corroborating
   47    - url: "https://anderskristiansen.com/post/2026/apim-legacy-access/"
   48      publisher: "Anders Kristiansen (independent practitioner)"
   49      date: "2026-11-21"
   50      role: corroborating
   51    - url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934"
   52      publisher: "Microsoft Security Update Guide (CVE-2026-139934)"
   53      date: "2026-12-03"
   54      role: corroborating
   55  closed_sources: []
   56  evidence:
        … 4 evidence record(s) unchanged since 093c17e266d85f8157633cd605589fa7e0c045ad, lines 57-71
   72    - quote: "Microsoft remediated the platform issue on November 19, 2026, but that remediation does not invalidate previously exposed credentials."
   73      publisher: "Microsoft Security Update Guide (CVE-2026-139934)"
   74      source_url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934"
   75  verification: multi-source
   76  sourcing_note: >
   77    NSM, the Norwegian national authority, states the exploitation, the victims and the remediation, and Microsoft's own security-guide record of 2026-12-03 confirms the exploitation, the scope and the remediation date. Equinor and Skagerak Energi describe their own incidents without naming Azure API Management; that link comes from NSM and SecurityWeek.
   78  confidence: high
   79  references: []
   80  deep_dive: false
   81  deep_dive_category: null
   82  org_triage: null
   83  classification:
   84    reliability: A
   85    credibility: 2
   86  watchlist_hit: false
   87  actions:
   88    - "On every Azure API Management Classic instance (Developer, Basic, Standard, Premium), read Azure Service Health notification MZK9-GH0 for exposure and rotate every named value, backend credential, identity-provider client secret, subscription key and token the instance held, plus the Key Vault secrets it references, unless they were already rotated after that notification, then review Activity, gateway, Key Vault and service-principal sign-in logs for use of the old values."
   89  updates:
   90    - at: "2026-12-04T04:29:08Z"
   91      run_id: 2026-12-04T0355Z-intel
   92      type: update
   93      summary: >
   94        Microsoft's security-guide record of 2026-12-03 assigns CVE-2026-139934 (CVSS 3.1 9.8) to the
   95        Classic-tier secrets exposure, marks it exploited and says the platform fix of 2026-11-19 does not
   96        invalidate exposed credentials, so customers with exposed instances must rotate APIM secrets and the
   97        Key Vault secrets it references.
   98      fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title]
   99  migrated_from: null
  100  ---
  101  
  102  Norway's National Security Authority (NSM) said on 2026-11-20, in a post updated on 2026-11-23, that an unknown actor has actively gone after access tokens, secrets and named values in Azure API Management (APIM), that Equinor and Skagerak Energi are among the organisations hit, and that the flaw also affects several sectors in Norway and beyond its borders (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)). NSM says it is still uncertain how widely the flaw has been and is being exploited, and that it has no indication so far that compromises or attempts have affected deliveries at Norwegian organisations (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)).
  103  
  104  A customer's copy of Microsoft's notice, reported by SecurityWeek, says Microsoft discovered the issue on 2026-11-18 and closed the access path the next day, and that an unauthorized party could have used it to reach secrets stored in Azure API Management Classic instances before Microsoft identified the issue; exposed data can include secrets stored as named values, client secrets for identity providers, subscription keys and tokens for APIM's direct management APIs, and instances on the v2 tiers are not affected ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)). Equinor reported its attack on 2026-11-17 and said on 2026-11-20 that it had been stopped ([Equinor, 2026-11-17](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack)); Skagerak Energi reported a possible attempted attack on 2026-11-18 and said operations were not affected ([Skagerak Energi, 2026-11-18](https://www.skagerakenergi.no/presse/pressemeldinger/skagerak-energi-utsatt-for-forsok-pa-cyberangrep)). Microsoft's security-guide record for CVE-2026-139934 rates it Critical (CVSS 3.1 9.8), marks it exploited, and says an unauthorized attacker could send crafted network requests to a Classic instance and perform administrative operations, including secrets management ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). Microsoft says it remediated the platform on 2026-11-19, which does not invalidate previously exposed credentials ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)); the record names no actor.
  105  
  106  NSM tells every APIM user to assume that secrets and named values are exposed and to rotate all tokens and secrets, to map what sits behind each instance to judge the potential scope, and to check whether the instance has been updated (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)).
  107  
  108  **Exposure:** NSM's guide reads the RuntimeVersion from the gateway's internal-status page: 0.52.x is patched from build 31936, 0.53.x from build 31938, lower numbers are still vulnerable, and patterns such as 0.53.4608.0 are v2 or Consumption tier and not vulnerable; an organisation whose instance is not updated is asked to contact the vendor, and one that sees signs of compromise to contact NSM (translated from Norwegian) ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)).
  109  
  110  **Detection:** an independent practitioner's hunting map, which is not a confirmed attack chain, points to the Azure Activity log for secret-list requests and configuration changes, APIM gateway logs for newly seen subscription identifiers and tracing requests, developer-portal audit logs to see whether an unused portal is in use, Entra service-principal sign-ins for use of the app credentials APIM held, Key Vault audit logs for reads of the secrets APIM references, and Microsoft Graph activity logs; calls to the retired direct Management API do not appear in the Activity log ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).
  111  
  112  **Defender takeaway:** patching is not the end: NSM says to treat every APIM instance's secrets as lost, while Microsoft limits rotation to exposed Classic instances, not v2 or Consumption tiers ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)); on the Classic instances rotate them all and then hunt for their use; the practitioner guide also advises switching off the retired direct Management API and closing an unused developer portal ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).
  113  
  114  ## Update — 2026-12-04T04:29:08Z
  115  
  116  Microsoft's Security Update Guide record for CVE-2026-139934, released 2026-12-03, titles it an Azure API Management elevation of privilege vulnerability, scores it CVSS 3.1 9.8 and marks it as exploited ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). It points Classic Developer, Basic, Standard and Premium customers to the Azure Service Health notification of 2026-11-24 (tracking ID MZK9-GH0), tells exposed customers to rotate credentials and secrets stored in APIM and the Azure Key Vault secrets APIM references, and says credentials rotated after the first or second notification need no second rotation; it lists no download because Microsoft remediated the platform on 2026-11-19 and that does not invalidate previously exposed credentials ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). The record does not mention NSM, the Norwegian victims or the RuntimeVersion check NSM describes; it fits the exposure NSM reported, secrets and named values in APIM with the v2 and Consumption tiers not vulnerable ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)), and the closure of the access path the day after Microsoft identified the issue on 2026-11-18, which SecurityWeek reports from a customer's copy of the notice ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 093c17e266d85f8157633cd605589fa7e0c045ad: removed [-...-], added {+...+}, @@ gives the line numbers)

@@ -4,2 +4,2 @@ kind: incident
title: "Azure API Management [-Classic: a flaw let an unknown actor take secrets, named values-]{+Classic CVE-2026-139934: secrets exposed+} and [-tokens from APIM instances; Norway's-]{+exploited, Microsoft says exposed instances rotate;+} NSM names Equinor and Skagerak [-Energi among those hit and tells every APIM user to treat secrets as exposed and rotate them after Microsoft's 2026-11-19 mitigation"-]{+(CVSS 9.8)"+}
headline: "Azure APIM Classic {+CVE-2026-139934 exploited,+} secrets [-exposed and exploited;-]{+exposed;+} NSM:[-assume compromise,-] rotate every [-token and secret"-]{+secret, Microsoft: on exposed instances"+}
@@ -7 +7 @@ summary: >
  Norway's NSM said on 2026-11-20 that an unknown actor actively went after access tokens, secrets and named values in Azure API Management, that[-the flaw hit several Norwegian organisations including-] Equinor and Skagerak [-Energi,-]{+Energi are among the organisations hit,+} and that[-it also affects-] other sectors and [-countries. Microsoft, in a customer notice quoted by SecurityWeek, identified-]{+countries are affected. Microsoft's security-guide record of 2026-12-03 assigns CVE-2026-139934 (CVSS 3.1 9.8), marks it exploited, says+} the [-issue-]{+platform was remediated+} on [-2026-11-18-]{+2026-11-19+} and [-closed the access path on 2026-11-19,-]{+that this does not invalidate exposed credentials,+} and [-says Classic instances were-]{+tells Classic-tier customers with+} exposed [-before it identified-]{+instances to rotate APIM secrets and+} the [-issue while-]{+Key Vault secrets it references;+} v2 {+and Consumption+} tiers are not affected.[-NSM tells every APIM user to assume secrets and named values are exposed and to rotate all tokens and secrets.-]
@@ -9 +9 @@ discovered_at: "2026-11-24T04:32:00Z"
updated_at: [-null-]{+"2026-12-04T04:29:08Z"+}
@@ -20 +20,10 @@ affected_products: ["Azure API Management"]
cves:
  [-[]-]{+- id: CVE-2026-139934+}
{+    cvss: "9.8"+}
{+    epss: null+}
{+    type: priv-esc+}
{+    vector: zero-click+}
{+    auth: pre-auth+}
{+    status: [exploited]+}
{+    affected: "Azure API Management Classic tiers (Developer, Basic, Standard, Premium); v2 and Consumption tiers are not affected"+}
{+    fixed: "platform remediated by Microsoft on 2026-11-19, no update to install; previously exposed credentials must be rotated"+}
@@ -32 +41 @@ sources:
    date: [-"2026-11-20"-]{+"2026-11-17"+}
@@ -41,0 +51,4 @@ sources:
  {+- url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934"+}
{+    publisher: "Microsoft Security Update Guide (CVE-2026-139934)"+}
{+    date: "2026-12-03"+}
{+    role: corroborating+}
@@ -58,0 +72,3 @@ evidence:
  {+- quote: "Microsoft remediated the platform issue on November 19, 2026, but that remediation does not invalidate previously exposed credentials."+}
{+    publisher: "Microsoft Security Update Guide (CVE-2026-139934)"+}
{+    source_url: "https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934"+}
@@ -61 +77 @@ sourcing_note: >
  NSM, the Norwegian national authority, states the exploitation, the victims and the [-remediation;-]{+remediation, and+} Microsoft's [-customer notice is known only through SecurityWeek's quotation-]{+own security-guide record+} of [-it.-]{+2026-12-03 confirms the exploitation, the scope and the remediation date.+} Equinor and Skagerak Energi describe their own incidents [-and do not name-]{+without naming+} Azure API Management; [-the-]{+that+} link comes from NSM and SecurityWeek.[-The Equinor page was first published on 2026-11-17 and last updated on 2026-11-20, and its citation carries the last update date. No CVE id appears in any source read. Anders Kristiansen's page is dated 2026-11-21 and describes the events of 2026-11-20.-]
@@ -72,2 +88,11 @@ actions:
  - "On every Azure API Management [-instance,-]{+Classic instance (Developer, Basic, Standard, Premium),+} read [-the gateway RuntimeVersion as NSM describes (0.52.x is patched from build 31936, 0.53.x from build 31938,-]{+Azure Service Health notification MZK9-GH0 for exposure+} and[-v2 or Consumption-tier patterns are not affected) and, whatever the result,-] rotate every named value, backend credential, identity-provider client secret, subscription key and token the instance held, plus the Key Vault secrets it references, {+unless they were already rotated after that notification,+} then review[-the-] Activity, gateway, Key Vault and service-principal sign-in logs for use of the old [-values, because NSM says-]{+values."+}
{+updates:+}
{+  - at: "2026-12-04T04:29:08Z"+}
{+    run_id: 2026-12-04T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Microsoft's security-guide record of 2026-12-03 assigns CVE-2026-139934 (CVSS 3.1 9.8)+} to [-assume-]{+the+}
{+      Classic-tier+} secrets {+exposure, marks it exploited+} and[-named values are exposed and Microsoft's notice-] says[-Classic instances were exposed before Microsoft identified-] the [-issue on 2026-11-18-]{+platform fix of 2026-11-19 does not+}
{+      invalidate exposed credentials, so customers with exposed instances must rotate APIM secrets+} and [-mitigated-]{+the+}
{+      Key Vault secrets+} it [-on 2026-11-19."-]
[-updates: []-]{+references.+}
{+    fields: [actions, body, cves, evidence, headline, sources, sourcing_note, summary, title]+}
@@ -79 +104 @@ Norway's National Security Authority (NSM) said on 2026-11-20, in a post updated
{+A customer's copy of+} Microsoft's[-customer-] notice, [-read-]{+reported+} by SecurityWeek, says Microsoft discovered the issue on 2026-11-18 and closed the access path the next day, and that an unauthorized party could have used it to reach secrets stored in Azure API Management Classic instances before Microsoft identified the issue; exposed data can include secrets stored as named values, client secrets for identity providers, subscription keys and tokens for APIM's direct management APIs, and instances on the v2 tiers are not affected ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)).[-SecurityWeek adds that Microsoft noted Classic tiers that do not follow its documented security guidance are affected ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)).-] Equinor reported its attack on [-2026-11-17, said on 2026-11-19 that it did not appear to target Equinor specifically-]{+2026-11-17+} and {+said+} on 2026-11-20 that [-the attack-]{+it+} had been stopped ([Equinor, [-2026-11-20](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack));-]{+2026-11-17](https://www.equinor.com/news/20261711-equinor-detected-cyber-attack));+} Skagerak Energi reported a possible attempted attack on 2026-11-18 and said operations[-and production-] were not affected[-and there was no indication that information had left-] ([Skagerak Energi, 2026-11-18](https://www.skagerakenergi.no/presse/pressemeldinger/skagerak-energi-utsatt-for-forsok-pa-cyberangrep)). [-No source-]{+Microsoft's security-guide record for CVE-2026-139934 rates it Critical (CVSS 3.1 9.8), marks it exploited, and says an unauthorized attacker could send crafted network requests to a Classic instance and perform administrative operations, including secrets management ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). Microsoft+} says [-how-]{+it remediated+} the [-flaw works, who-]{+platform on 2026-11-19, which does not invalidate previously exposed credentials ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934));+} the [-actor is or how many tenants lost secrets.-]{+record names no actor.+}
@@ -85 +110,5 @@ NSM tells every APIM user to assume that secrets and named values are exposed an
**Detection:** an independent practitioner's hunting map, which is not a confirmed attack chain, points to the Azure Activity log for secret-list requests and configuration changes, APIM gateway logs for newly seen subscription identifiers and tracing requests, developer-portal audit logs to see whether an unused portal is in use, Entra service-principal sign-ins for use of the app credentials APIM held, Key Vault audit logs for reads of the secrets APIM references, and Microsoft Graph activity logs; calls to the retired direct Management API do not appear in the Activity log ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).

[-Credentials lifted from-]{+**Defender takeaway:** patching is not the end: NSM says to treat every+} APIM [-can be used against outside services,-]{+instance's secrets as lost, while Microsoft limits rotation to exposed Classic instances, not v2 or Consumption tiers ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)); on the Classic instances rotate them all+} and {+then hunt for their use;+} the [-damage depends on each credential's permissions ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)).-]{+practitioner guide also advises switching off the retired direct Management API and closing an unused developer portal ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).+}

{+## Update — 2026-12-04T04:29:08Z+}
@@ -87 +116 @@ NSM tells every APIM user to assume that secrets and named values are exposed an
[-**Defender takeaway:** patching is not-]{+Microsoft's Security Update Guide record for CVE-2026-139934, released 2026-12-03, titles it an Azure API Management elevation of privilege vulnerability, scores it CVSS 3.1 9.8 and marks it as exploited ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). It points Classic Developer, Basic, Standard and Premium customers to+} the [-end: treat every-]{+Azure Service Health notification of 2026-11-24 (tracking ID MZK9-GH0), tells exposed customers to rotate credentials and secrets stored in+} APIM [-instance as having lost-]{+and+} the {+Azure Key Vault+} secrets {+APIM references, and says credentials rotated after the first or second notification need no second rotation;+} it [-held, rotate them all-]{+lists no download because Microsoft remediated the platform on 2026-11-19+} and [-then hunt for their use; the practitioner guide also advises switching off the retired direct Management API-]{+that does not invalidate previously exposed credentials ([Microsoft, 2026-12-03](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934)). The record does not mention NSM, the Norwegian victims or the RuntimeVersion check NSM describes; it fits the exposure NSM reported, secrets+} and [-closing an unused developer portal ([Anders Kristiansen, 2026-11-21](https://anderskristiansen.com/post/2026/apim-legacy-access/)).-]{+named values in APIM with the v2 and Consumption tiers not vulnerable ([NSM, 2026-11-20](https://nsm.no/aktuelt/nsm-deler-tiltak-mot-sarbarhet-i-azure-api-management)), and the closure of the access path the day after Microsoft identified the issue on 2026-11-18, which SecurityWeek reports from a customer's copy of the notice ([SecurityWeek, 2026-11-23](https://www.securityweek.com/azure-flaw-exploited-to-target-secrets-at-norwegian-energy-firms/)).+}

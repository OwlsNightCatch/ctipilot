# review entries/2026-12-25/cleverreach-breach-intruders-exploited-an-unknown-flaw.md against fb99efd39b7ee9df86dce8146a45b4ed06a10d97 for 2026-12-29T0355Z-intel: current state and every change whole; collapsed: sources 1/1, evidence 0/1, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "CleverReach breach: intruders exploited an unknown flaw and reached customer data, DKIM keys and API tokens"
    5  headline: "CleverReach breach reached DKIM keys, API tokens and password hashes: change passwords and keys"
    6  summary: >
    7    CleverReach reports that in the night to 22 December 2026 unauthorised parties exploited a previously
    8    unknown vulnerability and reached customer master data, bcrypt password hashes, DKIM keys and REST API
    9    OAuth tokens, and in some cases recipient addresses. It deleted all OAuth tokens. Customers should set
   10    new passwords, regenerate DKIM keys and reconnect integrations.
   11  discovered_at: "2026-12-25T04:32:00Z"
   12  updated_at: "2026-12-29T04:46:00Z"
   13  event_date: "2026-12-22"
   14  run_id: 2026-12-25T0355Z-intel
   15  priority: notable
   16  immediate_action: null
   17  tags: [data-breach, zero-day]
   18  regions: [dach]
   19  sectors: [technology, public-sector]
   20  entities: ["incident:cleverreach-data-theft-2026-12"]
   21  techniques: [T1190]
   22  affected_products: []
   23  cves: []
   24  sources:
        … 1 sources record(s) unchanged since fb99efd39b7ee9df86dce8146a45b4ed06a10d97, lines 25-28
   29  closed_sources: []
   30  evidence:
   31    - quote: "Unauthorised third parties exploited a previously unknown security flaw and thereby briefly gained access to part of our systems. (translated from German)"
   32      original: "Unbefugte Dritte haben eine bis dahin unbekannte Sicherheitslücke ausgenutzt und sich so kurzzeitig Zugriff auf einen Teil unserer Systeme verschafft."
   33      publisher: "CleverReach"
   34  verification: single-source-victim
   35  sourcing_note: "CleverReach's notice is the only account; it states no attacker identity and no vulnerability detail."
   36  confidence: high
   37  references: []
   38  deep_dive: false
   39  deep_dive_category: null
   40  org_triage: null
   41  classification:
   42    reliability: B
   43    credibility: 2
   44  watchlist_hit: false
   45  actions:
   46    - "If your organisation uses CleverReach: set new passwords (also wherever reused), turn on two-factor login, generate new DKIM keys and update the DNS records, reconnect every REST API integration and check the account's user data and settings for unauthorised changes."
   47  updates:
   48    - at: "2026-12-29T04:46:00Z"
   49      run_id: 2026-12-29T0355Z-intel
   50      type: update
   51      summary: >
   52        CleverReach's notice, as of 28 December, says the foreign access was detected on 22 December 2026 at
   53        06:02 and ended at 06:52, and that the pattern was a generic attack on sending accounts to send
   54        phishing mail.
   55      fields: [body, evidence]
   56  migrated_from: null
   57  ---
   58  
   59  In the night to 22 December 2026, unauthorised parties exploited a previously unknown vulnerability in CleverReach's systems and briefly accessed part of them ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)). The notice, as of 28 December, says the foreign access was detected at 06:02 and ended at 06:52 on 22 December 2026, and calls the pattern a generic attack on sending accounts to send phishing mail ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)). Data affected, varying by account, are user names, user e-mail addresses, postal address, phone number, the bcrypt password hash, DKIM keys and REST API OAuth tokens; recipient addresses are affected only for accounts whose notification e-mail carries the note "Auftragsverarbeitungs-Daten" (data processed on the customer's behalf), and card, PayPal, SEPA and tracking data are not ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)). The company deleted all OAuth tokens as a precaution and reported the incident to the data protection authority and the Lower Saxony state criminal police ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).
   60  
   61  **Exposure:** Organisations with a CleverReach account for newsletters or mailings; the notification e-mail says whether recipient addresses were involved ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).
   62  
   63  **Detection:** Review the account's stored user data and settings for unauthorised changes, and treat mails claiming to come from CleverReach with particular care ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).
   64  
   65  **Defender takeaway:** Rotate passwords, DKIM keys (with the matching DNS records) and REST API connections now, so mail signing and integrations rest on new secrets ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).
   66  
   67  ## Update — 2026-12-29T04:46:00Z
   68  
   69  CleverReach's notice, as of 28 December, says the foreign access was detected on 22 December 2026 at 06:02 and ended at 06:52, and that the pattern was a generic attack on sending accounts to send phishing mail ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain fb99efd39b7ee9df86dce8146a45b4ed06a10d97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -12 +12 @@ discovered_at: "2026-12-25T04:32:00Z"
updated_at: [-null-]{+"2026-12-29T04:46:00Z"+}
@@ -32 +32 @@ evidence:
… haben eine bis dahin unbekannte Sicherheitslücke ausgenutzt und sich so [-kurzfristig-]{+kurzzeitig+} Zugriff auf einen Teil unserer Systeme verschafft."
@@ -47 +47,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-29T04:46:00Z"+}
{+    run_id: 2026-12-29T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      CleverReach's notice, as of 28 December, says the foreign access was detected on 22 December 2026 at+}
{+      06:02 and ended at 06:52, and that the pattern was a generic attack on sending accounts to send+}
{+      phishing mail.+}
{+    fields: [body, evidence]+}
@@ -51 +59 @@ migrated_from: null
… CleverReach's systems and briefly accessed part of them ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)). {+The notice, as of 28 December, says the foreign access was detected at 06:02 and ended at 06:52 on 22 December 2026, and calls the pattern a generic attack on sending accounts to send phishing mail ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).+} Data affected, varying by account, are user names, user e-mail …
@@ -57,0 +66,4 @@ In the night to 22 December 2026, unauthorised parties exploited a previously un

{+## Update — 2026-12-29T04:46:00Z+}

{+CleverReach's notice, as of 28 December, says the foreign access was detected on 22 December 2026 at 06:02 and ended at 06:52, and that the pattern was a generic attack on sending accounts to send phishing mail ([CleverReach, 2026-12-24](https://support.cleverreach.com/hc/de/articles/42002378710930-Wichtige-Informationen-zu-einem-Sicherheitsvorfall)).+}

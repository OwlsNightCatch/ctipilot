# review entries/2026-12-27/konfipay-cisbox-payment-platform-intrusion-unauthorised.md against 2fa6ea32897234577429083bac346b7f1c0f298b for 2026-12-27T1406Z-audit: current state and every change whole; collapsed: sources 3/3, evidence 1/1, updates 0/1, sections 0/0 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "konfipay (cisbox) payment platform intrusion: unauthorised payments reported, EBICS access to be treated as compromised"
    5  headline: "konfipay: intruders had access from 17 December and submitted some unauthorised payments, report says"
    6  summary: >
    7    Intruders reached the konfipay EBICS payment platform from 17 December and submitted unauthorised payments in some cases, BornCity reports from a cisbox customer e-mail. Customers are told to treat EBICS access as compromised.
    8  discovered_at: "2026-12-27T04:34:00Z"
    9  updated_at: null
   10  event_date: "2026-12-17"
   11  run_id: 2026-12-27T0355Z-intel
   12  priority: notable
   13  immediate_action: null
   14  tags: [data-breach, cloud]
   15  regions: [dach, switzerland]
   16  sectors: [finance]
   17  entities: ["incident:konfipay-cisbox-2026-12", "product:cisbox-konfipay"]
   18  techniques: [T1657]
   19  affected_products: ["cisbox konfipay"]
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 22-33
   34  closed_sources: []
   35  evidence:
        … 1 evidence record(s) unchanged since 2fa6ea32897234577429083bac346b7f1c0f298b, lines 36-39
   40  verification: single-source
   41  sourcing_note: >
   42    The intrusion details rest on one cisbox customer e-mail relayed by BornCity; the operator's status page confirms an incident, shutdown and investigation, not the period, EBICS or payment details, as S-EDV reads it.
   43  confidence: medium
   44  references: []
   45  deep_dive: false
   46  deep_dive_category: null
   47  org_triage: null
   48  classification:
   49    reliability: C
   50    credibility: 3
   51  watchlist_hit: false
   52  actions:
   53    - "If your organisation pays through konfipay: check every transaction and open order on connected bank and PayPal accounts since 17 December, report unauthorised payments to the bank, set up EBICS access anew and delete linked PayPal API keys."
   54  updates:
   55    - at: "2026-12-27T15:10:03Z"
   56      run_id: 2026-12-27T1406Z-audit
   57      type: improvement
   58      internal: true
   59      summary: >
   60        The data named are the names and e-mail addresses of users, not login names.
   61      fields: [body]
   62  migrated_from: null
   63  ---
   64  
   65  A cisbox customer e-mail, relayed by BornCity, says unauthorised parties had access to parts of the konfipay payment platform from 17 December, retrieved data and in some cases submitted unauthorised payments. The company took konfipay offline on 23 December, blocked the abused access, began exchanging EBICS keys and informed the banks and the Baden-Württemberg state criminal police. The data named is users' names and e-mail addresses, bank details and EBICS access, which cisbox treats as compromised; payment data may also be affected ([BornCity, 2026-12-25](https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/)). The operator's status notice of 25 December confirms a security incident, a precautionary shutdown and an investigation, but S-EDV says it does not confirm the period, EBICS or payment details ([S-EDV, 2026-12-26](https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen)). No source states how the intruders got in.
   66  
   67  **Exposure:** konfipay customers. cisbox's product page, as of 27 December, lists Swiss and Liechtenstein banks among those integrated ([cisbox, 2025-03-11](https://www.cisbox.com/konfipay/)). BornCity notes that konfipay processes data on customers' behalf, so an affected customer may have its own notification duty (Art. 33 GDPR, 72 hours from awareness) ([BornCity, 2026-12-25](https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/)).
   68  
   69  **Defender takeaway:** submit urgent payments directly at the bank after checking konfipay did not already execute them, and expect impersonation of konfipay, cisbox or your bank ([BornCity, 2026-12-25](https://borncity.com/blog/2026/12/26/sicherheits-news-sammelbeitrag-zum-26-12-2026/)). S-EDV also advises halting ERP and accounting runs into konfipay, so orders do not pile up ([S-EDV, 2026-12-26](https://s-edv.com/news/konfipay-sicherheitsvorfall-dezember-2026-ebics-konten-pruefen)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 2fa6ea32897234577429083bac346b7f1c0f298b: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -54 +54,8 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-27T15:10:03Z"+}
{+    run_id: 2026-12-27T1406Z-audit+}
{+    type: improvement+}
{+    internal: true+}
{+    summary: >+}
{+      The data named are the names and e-mail addresses of users, not login names.+}
{+    fields: [body]+}
@@ -58 +65 @@ migrated_from: null
… and the Baden-Württemberg state criminal police. The data named is [-user-]{+users'+} names and e-mail addresses, bank details and EBICS access, which …

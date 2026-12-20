# review entries/2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data.md against 49f2002ace9c59da4181c14dd76270732fe1404a for 2026-12-20T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "SIG, Geneva's public utility, reports theft of customer data; no bank data or passwords taken"
    5  headline: "SIG, Geneva's public utility, reports theft of customer data; phishing is the stated risk"
    6  summary: >
    7    Services industriels de Genève (SIG) says that data of private customers was stolen on 2026-12-16, mainly customer and contract numbers, postal and e-mail addresses and phone numbers; 20 Minutes reports that SIG's first findings count 13,130 of its 225,000 customers. SIG says no bank data or passwords were taken and businesses are not affected; it e-mailed those concerned, suspended some digital services and applied recent security updates. SIG names no vector or actor; the press cites a hedged online-form flaw and an unconfirmed actor suggestion, and phishing in SIG's name is the stated risk.
    8  discovered_at: "2026-12-18T04:33:20Z"
    9  updated_at: "2026-12-20T04:32:51Z"
   10  event_date: "2026-12-16"
   11  run_id: 2026-12-18T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [data-breach, phishing]
   15  regions: [switzerland]
   16  sectors: [public-sector]
   17  entities: ["incident:sig-geneve-customer-data-theft-2026-12"]
   18  techniques: [T1190]
   19  affected_products: []
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 22-33
   34    - url: "https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272"
   35      publisher: "20 Minutes (second report)"
   36      date: "2026-12-19"
   37      role: corroborating
   38  closed_sources: []
   39  evidence:
        … 2 evidence record(s) unchanged since 49f2002ace9c59da4181c14dd76270732fe1404a, lines 40-47
   48  verification: single-source-victim
   49  sourcing_note: >
   50    SIG's own notice, which prints no date and was read on 2026-12-18 and again on 2026-12-20, is the primary source; Keystone-ATS and 20 Minutes relay SIG's statement of 2026-12-17, which 20 Minutes calls a communiqué. The notice gives a magnitude of several thousand customers and no vector; 20 Minutes' second report of 2026-12-19 carries the exact count, which it attributes to SIG's first findings, and relays the Tribune de Genève, whose article was not read, for the online-form flaw and an unnamed specialist's actor suggestion.
   51  confidence: medium
   52  references:
   53    - 2026-11-30/tpg-geneva-webshop-data-leak-phishing-wave
   54    - 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily
   55  deep_dive: false
   56  deep_dive_category: null
   57  org_triage: null
   58  classification:
   59    reliability: B
   60    credibility: 2
   61  watchlist_hit: false
   62  actions: []
   63  updates:
   64    - at: "2026-12-20T04:32:51Z"
   65      run_id: 2026-12-20T0355Z-intel
   66      type: update
   67      summary: >
   68        20 Minutes reports that SIG's first findings count 13,130 of its 225,000 customers and, citing the
   69        Tribune de Genève, that the attackers would have exploited a flaw in an online form on SIG's
   70        website; a dark-web monitoring specialist suggests a possible link with the Infomaniak attack and
   71        the group N0M, which neither the authorities nor the companies confirm.
   72      fields: [body, references, sources, sourcing_note, summary, techniques]
   73  migrated_from: null
   74  ---
   75  
   76  Services industriels de Genève (SIG) says that on 2026-12-16 data of several thousand private customers, mainly customer and contract numbers, postal and e-mail addresses and phone numbers, was stolen; no bank data or passwords were taken and businesses are not affected ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)). Keystone-ATS and 20 Minutes place the theft in an online service ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)). Neither SIG nor the relays name a vector or an actor ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees); [Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)).
   77  
   78  SIG warns of follow-on e-mails, texts or WhatsApp messages posing as SIG and advises checking the sender ([SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)), and Keystone-ATS reports no fraudulent use observed ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124)).
   79  
   80  **Defender takeaway:** a public utility or shared-service portal that runs a customer-facing online form should expect messages in its own name that quote real customer and contract numbers, and brief its staff and customers on that before they arrive; SIG itself gives no vector to hunt for, and the one press report of one, a flaw in an online form, is hedged ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272)).
   81  
   82  ## Update — 2026-12-20T04:32:51Z
   83  
   84  20 Minutes reports that SIG's first investigation shows data of 13,130 of its 225,000 customers was taken and, citing the Tribune de Genève, that the attackers would have exploited a flaw in an online form on SIG's website; SIG's own notice gives no exact count and no vector ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272); [SIG, 2026-12-18](https://ww2.sig-ge.ch/vol-donnees)). A dark-web monitoring specialist interviewed by the Tribune de Genève suggests a possible link with the early-December Infomaniak attack and the group N0M, which neither the authorities nor the companies concerned confirm; SIG sees no apparent link, and Infomaniak says SIG's customer data does not come from its attack ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272)).

## This fire's changes, word by word (git diff -U0 --word-diff=plain 49f2002ace9c59da4181c14dd76270732fe1404a: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -7 +7 @@ summary: >
  Services industriels de Genève (SIG) says that data of[-several thousand-] private customers was stolen on [-2026-12-16:-]{+2026-12-16, mainly+} customer and contract numbers, postal and e-mail addresses and phone [-numbers, mainly.-]{+numbers; 20 Minutes reports that SIG's first findings count 13,130 of its 225,000 customers.+} SIG says no bank data or passwords were taken and businesses are not affected; it e-mailed [-the customers-]{+those+} concerned, suspended some digital services and applied recent security [-updates, and told the Confederation. No-]{+updates. SIG names no+} vector or {+actor; the press cites a hedged online-form flaw and an unconfirmed+} actor [-is published-]{+suggestion,+} and[-no fraudulent use had been observed;-] phishing in SIG's name is the stated risk.
@@ -9 +9 @@ discovered_at: "2026-12-18T04:33:20Z"
updated_at: [-null-]{+"2026-12-20T04:32:51Z"+}
@@ -18 +18 @@ entities: ["incident:sig-geneve-customer-data-theft-2026-12"]
techniques: [-[]-]{+[T1190]+}
@@ -33,0 +34,4 @@ sources:
  {+- url: "https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272"+}
{+    publisher: "20 Minutes (second report)"+}
{+    date: "2026-12-19"+}
{+    role: corroborating+}
@@ -46 +50 @@ sourcing_note: >
… own notice, which prints no date and was read on [-2026-12-18,-]{+2026-12-18 and again on 2026-12-20,+} is the primary source; Keystone-ATS and 20 Minutes relay SIG's statement of 2026-12-17, which 20 Minutes calls a communiqué. [-None of the three says what flaw the security fixes closed, and SIG-]{+The notice+} gives a magnitude of several thousand [-customers,-]{+customers and no vector; 20 Minutes' second report of 2026-12-19 carries the exact count, which it attributes to SIG's first findings, and relays the Tribune de Genève, whose article was+} not {+read, for the online-form flaw and+} an [-exact count.-]{+unnamed specialist's actor suggestion.+}
@@ -49,0 +54 @@ references:
  {+- 2026-12-05/infomaniak-web-hosting-unauthorised-download-of-daily+}
@@ -58 +63,10 @@ actions: []
updates:
  [-[]-]{+- at: "2026-12-20T04:32:51Z"+}
{+    run_id: 2026-12-20T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      20 Minutes reports that SIG's first findings count 13,130 of its 225,000 customers and, citing the+}
{+      Tribune de Genève, that the attackers would have exploited a flaw in an online form on SIG's+}
{+      website; a dark-web monitoring specialist suggests a possible link with the Infomaniak attack and+}
{+      the group N0M, which neither the authorities nor the companies confirm.+}
{+    fields: [body, references, sources, sourcing_note, summary, techniques]+}
@@ -62 +76 @@ migrated_from: null
… an online service ([Keystone-ATS via bluewin, 2026-12-17](https://www.bluewin.ch/fr/infos/suisse/gen-ve-les-sig-victimes-d-un-vol-de-donn-es-de-clients-li.3718124); [20 Minutes, 2026-12-17](https://www.20min.ch/fr/story/geneve-apres-les-tpg-les-sig-victimes-d-un-vol-de-donnees-en-ligne-103687386)). [-SIG e-mailed those concerned and suspended some digital services; neither-]{+Neither+} SIG nor the relays name a vector or an actor …
@@ -66 +80,5 @@ SIG warns of follow-on e-mails, texts or WhatsApp messages posing as SIG and adv
… its staff and customers on that before they arrive; SIG {+itself+} gives no vector to hunt [-for.-]{+for, and the one press report of one, a flaw in an online form, is hedged ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272)).+}

{+## Update — 2026-12-20T04:32:51Z+}

{+20 Minutes reports that SIG's first investigation shows data of 13,130 of … (105 words, whole in the current state above) … SIG's customer data does not come from its attack ([20 Minutes, 2026-12-19](https://www.20min.ch/fr/story/geneve-les-donnees-de-plus-de-13-000-usagers-des-sig-sont-dans-la-nature-103688272)).+}

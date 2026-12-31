# review entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 3/3, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
    1  ---
    2  schema: 1
    3  kind: incident
    4  title: "Blackboard LMS: unauthorised access to some customer environments through a single sign-on configuration issue"
    5  headline: "Blackboard took its learning platform offline after unauthorised access through an SSO configuration issue"
    6  summary: >
    7    Blackboard took its learning platform offline on 26 December after unauthorised access to some customer environments through a single sign-on issue. Make identity providers sign both SAML response and assertion.
    8  discovered_at: "2026-12-28T04:42:33Z"
    9  updated_at: "2026-12-31T04:48:33Z"
   10  event_date: "2026-12-26"
   11  run_id: 2026-12-28T0355Z-intel
   12  priority: routine
   13  immediate_action: null
   14  tags: [data-breach, identity, cloud]
   15  regions: [global, europe]
   16  sectors: [education]
   17  entities: ["incident:blackboard-lms-sso-unauthorised-access-2026-12", "product:blackboard-lms"]
   18  techniques: [T1190, T1606]
   19  affected_products: ["Blackboard LMS"]
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 22-33
   34  closed_sources: []
   35  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 36-41
   42  verification: single-source-victim
   43  sourcing_note: "The provider's own notices carry the facts; DHnet reports the effect on Belgian universities."
   44  confidence: high
   45  references: []
   46  deep_dive: false
   47  deep_dive_category: null
   48  org_triage: null
   49  classification:
   50    reliability: B
   51    credibility: 2
   52  surface_hit: false
   53  actions:
   54    - "Institutions on Blackboard LMS whose environment is not yet restored or not yet on the new SAML configuration: make your identity provider sign both the SAML response and the SAML assertion."
   55  updates:
   56    - at: "2026-12-31T04:48:33Z"
   57      run_id: 2026-12-31T0355Z-intel
   58      type: update
   59      summary: >
   60        Blackboard's page says the unauthorised access reached seven customers through behaviour that
   61        included single sign-on forgery; the platform is restored for the vast majority, and customers not
   62        yet on the new SAML configuration still have steps to take.
   63      fields: [actions, techniques, body]
   64  migrated_from: null
   65  ---
   66  
   67  Blackboard says a single sign-on configuration issue let an unauthorised party into a limited number of customer LMS environments, possibly affecting some institutions' data. It says it has contacted every institution it believes directly affected, that no unauthorised data access occurred elsewhere (an outside forensic analysis continues), and that it rotated potentially exposed credentials ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)). It took the platform offline in every region; on 27 December it said restoration had begun for most customers, test environments first, and expected all services within 24 to 36 hours. Some customers must first change authentication settings, and a signed-assertion update ships with the restore release ([Blackboard status page, 2026-12-27](https://status.blackboard.com/incidents/c35ypdd8l8zq)). Belgian universities' January exam preparation was disrupted ([DHnet, 2026-12-27](https://www.dhnet.be/actu/belgique/2026/12/27/bonne-nouvelle-pour-les-etudiants-en-blocas-apres-la-cyberattaque-la-plateforme-blackboard-devrait-etre-disponible-dans-les-24-a-36-heures-YS7GYFYYLRBUBERBMAQLQNC7TM/)).
   68  
   69  **Defender takeaway:** treat unexpected messages about this incident that ask for passwords, codes or payment as phishing ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)).
   70  
   71  ## Update — 2026-12-31T04:48:33Z
   72  
   73  Blackboard's page, updated 29 December, says the unauthorised access reached seven customers, in Spain, Bahrain, France, the Netherlands, the United Kingdom and Ireland, through behaviour that included single sign-on forgery, and that, on its investigation to date, technical integrations were not part of the vector. The platform is restored for the vast majority of customers; those not yet on the new SAML configuration still have steps to take ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)). No Swiss customer is listed.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-28T04:42:33Z"
updated_at: [-null-]{+"2026-12-31T04:48:33Z"+}
@@ -18 +18 @@ entities: ["incident:blackboard-lms-sso-unauthorised-access-2026-12", "product:b
techniques: [-[T1190]-]{+[T1190, T1606]+}
@@ -54,2 +54,10 @@ actions:
  - "Institutions on Blackboard [-LMS:-]{+LMS whose environment is not yet restored or not yet on the new SAML configuration:+} make your identity provider sign both the SAML response and the SAML [-assertion before service-]{+assertion."+}
{+updates:+}
{+  - at: "2026-12-31T04:48:33Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Blackboard's page says the unauthorised access reached seven customers through behaviour that+}
{+      included single sign-on forgery; the platform+} is restored for [-you."-]
[-updates: []-]{+the vast majority, and customers not+}
{+      yet on the new SAML configuration still have steps to take.+}
{+    fields: [actions, techniques, body]+}
@@ -61,0 +70,4 @@ Blackboard says a single sign-on configuration issue let an unauthorised party i

{+## Update — 2026-12-31T04:48:33Z+}

{+Blackboard's page, updated 29 December, says the unauthorised access reached seven customers, … (75 words, whole in the current state above) … still have steps to take ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)). No Swiss customer is listed.+}

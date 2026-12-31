# review entries/2026-12-28/blackboard-lms-unauthorised-access-to-some-customer.md against 0a54ccab45c2fc1658d5dd68a29500d2a53afa97 for 2026-12-31T0355Z-intel: current state and every change whole; collapsed: sources 3/4, evidence 2/2, updates 0/1, sections 0/1 (Read the file at those lines for any of them)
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
   18  techniques: [T1190]
   19  affected_products: ["Blackboard LMS"]
   20  cves: []
   21  sources:
        … 3 sources record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 22-33
   34    - url: "https://www.blackboard.com/outage-updates"
   35      publisher: "Blackboard"
   36      date: "2026-12-29"
   37      role: corroborating
   38  closed_sources: []
   39  evidence:
        … 2 evidence record(s) unchanged since 0a54ccab45c2fc1658d5dd68a29500d2a53afa97, lines 40-45
   46  verification: single-source-victim
   47  sourcing_note: "The provider's own notices carry the facts; DHnet reports the effect on Belgian universities."
   48  confidence: high
   49  references: []
   50  deep_dive: false
   51  deep_dive_category: null
   52  org_triage: null
   53  classification:
   54    reliability: B
   55    credibility: 2
   56  surface_hit: false
   57  actions:
   58    - "Institutions on Blackboard LMS: make your identity provider sign both the SAML response and the SAML assertion before service is restored for you."
   59  updates:
   60    - at: "2026-12-31T04:48:33Z"
   61      run_id: 2026-12-31T0355Z-intel
   62      type: update
   63      summary: >
   64        Blackboard says the unauthorised access reached seven customers, in Spain, Bahrain, France, the
   65        Netherlands, the United Kingdom and Ireland, through behaviour that included single sign-on forgery,
   66        and that technical integrations were not part of the vector.
   67      fields: [sources, body]
   68  migrated_from: null
   69  ---
   70  
   71  Blackboard says a single sign-on configuration issue let an unauthorised party into a limited number of customer LMS environments, possibly affecting some institutions' data. It says it has contacted every institution it believes directly affected, that no unauthorised data access occurred elsewhere (an outside forensic analysis continues), and that it rotated potentially exposed credentials ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)). It took the platform offline in every region; on 27 December it said restoration had begun for most customers, test environments first, and expected all services within 24 to 36 hours. Some customers must first change authentication settings, and a signed-assertion update ships with the restore release ([Blackboard status page, 2026-12-27](https://status.blackboard.com/incidents/c35ypdd8l8zq)). Belgian universities' January exam preparation was disrupted ([DHnet, 2026-12-27](https://www.dhnet.be/actu/belgique/2026/12/27/bonne-nouvelle-pour-les-etudiants-en-blocas-apres-la-cyberattaque-la-plateforme-blackboard-devrait-etre-disponible-dans-les-24-a-36-heures-YS7GYFYYLRBUBERBMAQLQNC7TM/)).
   72  
   73  **Defender takeaway:** treat unexpected messages about this incident that ask for passwords, codes or payment as phishing ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)).
   74  
   75  ## Update — 2026-12-31T04:48:33Z
   76  
   77  Blackboard says the unauthorised access reached seven customers, in Spain, Bahrain, France, the Netherlands, the United Kingdom and Ireland, through behaviour that included single sign-on forgery, and that technical integrations were not part of the vector ([Blackboard, 2026-12-29](https://www.blackboard.com/outage-updates)). No Swiss customer is listed.

## This fire's changes, word by word (git diff -U0 --word-diff=plain 0a54ccab45c2fc1658d5dd68a29500d2a53afa97: removed [-...-], added {+...+}, @@ gives the line numbers; unchanged words trimmed to 10 on each side of a change, an addition over 40 words shortened to its ends: the view above holds the current text whole)

@@ -9 +9 @@ discovered_at: "2026-12-28T04:42:33Z"
updated_at: [-null-]{+"2026-12-31T04:48:33Z"+}
@@ -33,0 +34,4 @@ sources:
  {+- url: "https://www.blackboard.com/outage-updates"+}
{+    publisher: "Blackboard"+}
{+    date: "2026-12-29"+}
{+    role: corroborating+}
@@ -55 +59,9 @@ actions:
updates:
  [-[]-]{+- at: "2026-12-31T04:48:33Z"+}
{+    run_id: 2026-12-31T0355Z-intel+}
{+    type: update+}
{+    summary: >+}
{+      Blackboard says the unauthorised access reached seven customers, in Spain, Bahrain, France, the+}
{+      Netherlands, the United Kingdom and Ireland, through behaviour that included single sign-on forgery,+}
{+      and that technical integrations were not part of the vector.+}
{+    fields: [sources, body]+}
@@ -61,0 +74,4 @@ Blackboard says a single sign-on configuration issue let an unauthorised party i

{+## Update — 2026-12-31T04:48:33Z+}

{+Blackboard says the unauthorised access reached seven customers, in Spain, Bahrain, France, … (43 words, whole in the current state above) … not part of the vector ([Blackboard, 2026-12-29](https://www.blackboard.com/outage-updates)). No Swiss customer is listed.+}

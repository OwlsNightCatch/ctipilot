---
schema: 1
kind: incident
title: "Blackboard LMS: unauthorised access to some customer environments through a single sign-on configuration issue"
headline: "Blackboard took its learning platform offline after unauthorised access through an SSO configuration issue"
summary: >
  Blackboard took its learning platform offline on 26 December after unauthorised access to some customer environments through a single sign-on issue. Make identity providers sign both SAML response and assertion.
discovered_at: "2026-12-28T04:42:33Z"
updated_at: "2026-12-31T04:48:33Z"
event_date: "2026-12-26"
run_id: 2026-12-28T0355Z-intel
priority: routine
immediate_action: null
tags: [data-breach, identity, cloud]
regions: [global, europe]
sectors: [education]
entities: ["incident:blackboard-lms-sso-unauthorised-access-2026-12", "product:blackboard-lms"]
techniques: [T1190, T1606]
affected_products: ["Blackboard LMS"]
cves: []
sources:
  - url: "https://www.blackboard.com/outage-updates"
    publisher: "Blackboard"
    date: "2026-12-27"
    role: primary
  - url: "https://status.blackboard.com/incidents/c35ypdd8l8zq"
    publisher: "Blackboard status page"
    date: "2026-12-27"
    role: corroborating
  - url: "https://www.dhnet.be/actu/belgique/2026/12/27/bonne-nouvelle-pour-les-etudiants-en-blocas-apres-la-cyberattaque-la-plateforme-blackboard-devrait-etre-disponible-dans-les-24-a-36-heures-YS7GYFYYLRBUBERBMAQLQNC7TM/"
    publisher: "DHnet (Belga)"
    date: "2026-12-27"
    role: corroborating
closed_sources: []
evidence:
  - quote: "unauthorized access to a limited number of customer LMS environments via a configuration issue in single sign on"
    publisher: "Blackboard"
    source_url: "https://www.blackboard.com/outage-updates"
  - quote: "Your IdP must sign both the SAML response and the SAML assertion."
    publisher: "Blackboard"
    source_url: "https://www.blackboard.com/outage-updates"
verification: single-source-victim
sourcing_note: "The provider's own notices carry the facts; DHnet reports the effect on Belgian universities."
confidence: high
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
surface_hit: false
actions:
  - "Institutions on Blackboard LMS whose environment is not yet restored or not yet on the new SAML configuration: make your identity provider sign both the SAML response and the SAML assertion."
updates:
  - at: "2026-12-31T04:48:33Z"
    run_id: 2026-12-31T0355Z-intel
    type: update
    summary: >
      Blackboard's page says the unauthorised access reached seven customers through behaviour that
      included single sign-on forgery; the platform is restored for the vast majority, and customers not
      yet on the new SAML configuration still have steps to take.
    fields: [actions, techniques, body]
migrated_from: null
---

Blackboard says a single sign-on configuration issue let an unauthorised party into a limited number of customer LMS environments, possibly affecting some institutions' data. It says it has contacted every institution it believes directly affected, that no unauthorised data access occurred elsewhere (an outside forensic analysis continues), and that it rotated potentially exposed credentials ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)). It took the platform offline in every region; on 27 December it said restoration had begun for most customers, test environments first, and expected all services within 24 to 36 hours. Some customers must first change authentication settings, and a signed-assertion update ships with the restore release ([Blackboard status page, 2026-12-27](https://status.blackboard.com/incidents/c35ypdd8l8zq)). Belgian universities' January exam preparation was disrupted ([DHnet, 2026-12-27](https://www.dhnet.be/actu/belgique/2026/12/27/bonne-nouvelle-pour-les-etudiants-en-blocas-apres-la-cyberattaque-la-plateforme-blackboard-devrait-etre-disponible-dans-les-24-a-36-heures-YS7GYFYYLRBUBERBMAQLQNC7TM/)).

**Defender takeaway:** treat unexpected messages about this incident that ask for passwords, codes or payment as phishing ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)).

## Update — 2026-12-31T04:48:33Z

Blackboard's page, updated 29 December, says the unauthorised access reached seven customers, in Spain, Bahrain, France, the Netherlands, the United Kingdom and Ireland, through behaviour that included single sign-on forgery, and that, on its investigation to date, technical integrations were not part of the vector. The platform is restored for the vast majority of customers; those not yet on the new SAML configuration still have steps to take ([Blackboard, 2026-12-27](https://www.blackboard.com/outage-updates)). No Swiss customer is listed.

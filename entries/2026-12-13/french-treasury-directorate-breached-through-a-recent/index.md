---
schema: 1
kind: incident
title: "French Treasury directorate breached through a recent critical flaw in a Microsoft application; services taken offline, no product or CVE named"
headline: "France's Treasury directorate breached via a recent critical Microsoft flaw; product and CVE not named, services offline"
summary: >
  France's Ministry of the Economy and Finance says a malicious actor exploited a recent critical flaw tied to a Microsoft application to reach the information system of the Direction générale du Trésor in the night of 9 to 10 December 2026, and that services were taken offline as a precaution. The communiqué names neither the product nor a CVE, and the minister's office reports no identified data theft at this stage.
discovered_at: "2026-12-13T04:23:36Z"
updated_at: null
event_date: "2026-12-10"
run_id: 2026-12-13T0356Z-intel
priority: notable
immediate_action: null
tags: [vulnerabilities]
regions: [europe]
sectors: [public-sector]
entities: ["incident:france-dg-tresor-intrusion-2026-12"]
techniques: [T1190]
affected_products: []
cves: []
sources:
  - url: "https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/"
    publisher: "Ministry of the Economy and Finance (communiqué no. 1323)"
    date: "2026-12-12"
    role: primary
  - url: "https://www.challenges.fr/economie/ce-que-lon-sait-de-la-nouvelle-cyberattaque-a-bercy-a-la-direction-generale-du-tresor_647560"
    publisher: "Challenges (AFP)"
    date: "2026-12-12"
    role: corroborating
closed_sources: []
evidence: []
verification: single-source-victim
sourcing_note: "The ministry's communiqué is the victim's own statement about its own incident, and the AFP report restates it with the minister's office's comment. Neither names the Microsoft product or the flaw."
confidence: medium
references: []
deep_dive: false
deep_dive_category: null
org_triage: null
classification:
  reliability: B
  credibility: 2
watchlist_hit: false
actions: []
updates: []
migrated_from: null
---

France's Ministry of the Economy and Finance said in a communiqué dated 2026-12-11 that the information system of the Direction générale du Trésor faces a cyberattack: in the night of 9 to 10 December 2026 a malicious actor exploited a recent critical flaw tied to a Microsoft application to access the directorate's system ([Ministry of the Economy and Finance, 2026-12-12](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/)). Services were taken offline preventively for the duration of the investigation ([Ministry of the Economy and Finance, 2026-12-12](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/)). The communiqué does not say which Microsoft software is involved, AFP notes, and the minister's office told AFP that no data theft had been identified at this stage ([Challenges (AFP), 2026-12-12](https://www.challenges.fr/economie/ce-que-lon-sait-de-la-nouvelle-cyberattaque-a-bercy-a-la-direction-generale-du-tresor_647560)). Separately, the Health and Labour ministries told AFP that a cyberattack detected on Sunday 2026-12-06 affected a hosting platform used by a few of their applications ([Challenges (AFP), 2026-12-12](https://www.challenges.fr/economie/ce-que-lon-sait-de-la-nouvelle-cyberattaque-a-bercy-a-la-direction-generale-du-tresor_647560)).

**Exposure:** the communiqué names neither product nor CVE, so exposure cannot be narrowed to a product from it.

**Defender takeaway:** confirm that the most recent critical Microsoft fixes are installed on the Microsoft applications you run, and decide beforehand which services you would take offline during an investigation, as the ministry did.

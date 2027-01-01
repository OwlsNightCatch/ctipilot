---
schema: 1
kind: incident
title: "Zapier: employee account used to query customers' Zap configurations, including credentials typed directly into steps"
headline: "Zapier: rotate credentials typed into Zap steps; Zap configurations were queried March to July 2026"
summary: >
  An intruder using a Zapier employee's account queried customers' Zap configurations between 30 March and 27 July 2026.
  Zapier says to rotate and revoke every credential typed directly into a Zap step.
discovered_at: "2027-01-01T04:39:00Z"
updated_at: null
event_date: "2026-07-27"
run_id: 2027-01-01T0355Z-intel
priority: notable
immediate_action: null
tags: [data-breach, cloud, identity, supply-chain]
regions: [global]
sectors: [technology]
entities: ["incident:zapier-unauthorised-access-2026-12"]
techniques: [T1078, T1552, T1213]
affected_products: []
cves: []
sources:
  - url: "https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool"
    publisher: "Zapier"
    date: "2026-12-31"
    role: primary
closed_sources: []
evidence:
  - quote: "While we cannot confirm which individual values were retained or used, you should treat any credentials entered directly into Zap steps as exposed."
    publisher: "Zapier"
    source_url: "https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool"
verification: single-source-victim
sourcing_note: "Zapier's bulletin about its own incident is the only account; it gives no number of affected customers and no cause for the account compromise."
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
  - "Rotate and revoke every credential typed directly into a Zap step, paused and deleted Zaps included, then check the activity logs of each service it opens, from 30 March, for unexpected API calls."
updates: []
migrated_from: null
---

Zapier says an unauthorised third party used a team member's account to reach Looker, its internal analytics tool, and used that account's permissions to query customer records and Zap configuration data between 30 March and 27 July 2026. It disabled the access. The queries also involved customer names, e-mail addresses, hashed passwords and some support-ticket content. Zapier has no evidence so far that credentials in standard App Connections or Zap execution data were affected ([Zapier, 2026-12-31](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool)).

**Exposure:** organisations with API keys, bearer tokens, authorization headers or passwords typed into Webhooks or Code steps, URLs or other step fields. Configuration of paused and deleted Zaps was queried too, and Zapier is notifying organisations where it identified credentials that may have been typed into steps ([Zapier, 2026-12-31](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool)).

**Detection:** the activity logs of each service whose credential sat in a step, from 30 March, for API calls or access you did not expect ([Zapier, 2026-12-31](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool)).

**Triage:** your Zaps call these services too, so the signal is a call that no workflow or integration of yours makes.

**Defender takeaway:** Zapier's cleanup tool can miss a key in a web address or unusual header and does not check deleted Zaps or older versions ([Zapier, 2026-12-31](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool)).

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:38:29Z · ended_at=2026-12-28T05:48:20Z · duration_seconds=591

## Verification report: 2026-12-28T0355Z-intel (iter4.s1, role confirmation)

### F8 Needs more research

#1 · 2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house · "heise reads the notification of customers and staff as customer data being involved"
  adesso's release says 'Die internen Systeme und weitere Projektmanagementinstanzen aus anderen Geschäftsbereichen von adesso sind von dem Vorfall nicht betroffen und stehen regulär zur Verfügung' (heise repeats it). The entry omits this, the one statement that tells an adesso customer, and a Swiss reader thinking of the EasyGov contract, who is not exposed; the summary only says no source says the Swiss subsidiary is affected. Fix: replace the heise sentence (it adds nothing to adesso's own notice to affected customers) with 'adesso says its internal systems and the project-management instances of its other business units are not affected', cited to the release, and drop heise from the sourcing_note if nothing else rests on it.
  class: scope

#2 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "IT Glue and Hudu: password reads through MSPbots API keys."
  Hudu's notice says 'Self-hosted customers: Preserve your web server or reverse proxy access logs now and review them for unfamiliar API activity.' The Detection bullet names no log, and actions[2] names 'documentation-tool audit logs', so a self-hosted Hudu operator is not told which rotating log holds the API-key reads. Fix: add to the bullet 'on self-hosted Hudu, in the web server or reverse proxy access logs' with the Hudu citation, and name those logs in actions[2].

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 0)

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house
  url_or_quote: "heise reads the notification of customers and staff as customer data being involved"
  summary: "adesso's release says 'Die internen Systeme und weitere Projektmanagementinstanzen aus anderen Geschäftsbereichen von adesso sind von dem Vorfall nicht betroffen und stehen regulär zur Verfügung' (heise repeats it). The entry omits this, the one statement that tells an adesso customer, and a Swiss reader thinking of the EasyGov contract, who is not exposed; the summary only says no source says the Swiss subsidiary is affected. Fix: replace the heise sentence (it adds nothing to adesso's own notice to affected customers) with 'adesso says its internal systems and the project-management instances of its other business units are not affected', cited to the release, and drop heise from the sourcing_note if nothing else rests on it."
- code: F8
  category: needs-more-research
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: "IT Glue and Hudu: password reads through MSPbots API keys."
  summary: "Hudu's notice says 'Self-hosted customers: Preserve your web server or reverse proxy access logs now and review them for unfamiliar API activity.' The Detection bullet names no log, and actions[2] names 'documentation-tool audit logs', so a self-hosted Hudu operator is not told which rotating log holds the API-key reads. Fix: add to the bullet 'on self-hosted Hudu, in the web server or reverse proxy access logs' with the Hudu citation, and name those logs in actions[2]."
```

## Retro

Checking the run record's notes about earlier fires cost most: their work folders exist only in git history, so each needed git ls-tree and git grep.
A note of the form 'a fire read X' that names the file showing it would make that check one call.

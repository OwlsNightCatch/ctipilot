**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-01T04:48:53Z · ended_at=2027-01-01T04:53:17Z · duration_seconds=264

## Verification report: 2027-01-01T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes · claim 4c13052727 · "Preserve Windows event and IIS logs before changing anything"
  The NCSC page does not say 'before changing anything': it says 'we urge you to immediatley disconnect it from the internet' and then, in step 1, 'Ensure that you preserve any Logs (Windows Event Logs, IIS-Logs)'. As written the sentence also contradicts actions[0] ('Disconnect ... then preserve evidence') and could make a responder delay disconnecting an exploited system. Fix: cut the sentence (actions[0] already carries log preservation) or write 'After disconnecting, preserve Windows event and IIS logs'.
  class: modality

#2 · 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes · claim a9e2d18764 · "Swiss web application for time tracking and expense management from VIS Consulting AG (NCSC Switzerland, 2026-12-31)."
  Registry product:vis-workone attributes 'Swiss' to NCSC Switzerland, whose post says only 'a web application for time tracking and expense solution from VIS Consulting AG'. Fix: drop 'Swiss' from the registry summary. The fact itself is true: https://vis-ag.ch/ (fetched this pass) gives VIS Consulting AG, addressLocality Lenzburg, addressCountry CH, but that page does not name WorkOne.

#4 · 2027-01-01/zapier-employee-account-used-to-query-customer-zap · claim ff13c78840 · "event_date: "2026-12-31""
  2026-12-31 is the bulletin's publication date; the primary dates the incident itself: 'query customer records and Zap configuration data accessible through the tool between March 30 and July 27, 2026'. event_date takes the incident's date where the primary gives one. Fix: 2026-03-30 (start of the window) or 2026-07-27 (its end).
  class: date

#5 · 2027-01-01/zapier-employee-account-used-to-query-customer-zap · claim 62521d152d · "Zapier is notifying organisations where it found such credentials"
  Dropped hedge (low severity): the page says 'We are directly notifying organizations where we have identified credentials that may have been entered directly into Zap steps.' Fix: 'where it identified credentials that may have been typed into steps'.
  class: modality

### F5 Claims missing inline citation

#3 · 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes · claim a7e0a43ec6 · "An unpatched flaw in VIS WorkOne, a Swiss time and expense application, is being exploited"
  No cited page calls the application or VIS Consulting AG Swiss (the NCSC post names only the vendor). Either drop 'Swiss' from the summary, or add https://vis-ag.ch/ as a corroborating source and say in the body that the vendor is VIS Consulting AG of Lenzburg with that citation.

### F11 Editorial / less-is-more flags

#6 · 2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes · "that application's legitimate sign-ins should come from the WorkOne server's own addresses"
  'that application' has no antecedent in the Triage line, and a server behind NAT signs in to Entra from its public egress IP, not its 'own addresses', so comparing against the server's address would flag every sign-in. Fix: 'WorkOne's Entra sign-ins should come from the server's outbound (egress) IP, so one from elsewhere is the signal.'

#7 · 2027-01-01/zapier-employee-account-used-to-query-customer-zap · "then check that service's activity logs from 30 March for unexpected API calls."
  actions[0] says 'that service' with no service named before it, and the clause restates the Detection line. Fix: 'then check the activity logs of each service it opens, from 30 March, ...', or end the action after 'paused and deleted Zaps included' and leave the log check to Detection.
  class: actions

#8 · 2027-01-01/zapier-employee-account-used-to-query-customer-zap · "or one from an unfamiliar client"
  Triage leans on 'unfamiliar client' with no baseline, and the bulletin gives none (it says only 'unexpected API calls or unauthorized access'). Fix: cut ', or one from an unfamiliar client'.

#9 · 2027-01-01/zapier-employee-account-used-to-query-customer-zap · "It disabled the access and now enforces SSO and multi-factor authentication without exceptions on internal analytics tools."
  Vendor-side hardening changes nothing a responder does or checks. Fix: keep 'It disabled the access' and cut the SSO/MFA clause.

### Verdict

NEEDS_FIXES (truth: 4, editorial: 1, advisory: 4)

Coverage: run-wide coverage checks belong to shard s1; in this shard no missed dedup match (neither item has an earlier entry in the store)
Claims: 36 in scope, 36 with a verdict row (F3 4, F5 1, ok 31)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "modality"
  entry: "2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes"
  claim_id: "4c13052727"
  url_or_quote: "Preserve Windows event and IIS logs before changing anything"
  summary: "The NCSC page does not say 'before changing anything': it says 'we urge you to immediatley disconnect it from the internet' and then, in step 1, 'Ensure that you preserve any Logs (Windows Event Logs, IIS-Logs)'. As written the sentence also contradicts actions[0] ('Disconnect ... then preserve evidence') and could make a responder delay disconnecting an exploited system. Fix: cut the sentence (actions[0] already carries log preservation) or write 'After disconnecting, preserve Windows event and IIS logs'."
- code: "F3"
  category: "claim-not-supported"
  entry: "2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes"
  claim_id: "a9e2d18764"
  url_or_quote: "Swiss web application for time tracking and expense management from VIS Consulting AG (NCSC Switzerland, 2026-12-31)."
  summary: "Registry product:vis-workone attributes 'Swiss' to NCSC Switzerland, whose post says only 'a web application for time tracking and expense solution from VIS Consulting AG'. Fix: drop 'Swiss' from the registry summary. The fact itself is true: https://vis-ag.ch/ (fetched this pass) gives VIS Consulting AG, addressLocality Lenzburg, addressCountry CH, but that page does not name WorkOne."
- code: "F5"
  category: "missing-citation"
  entry: "2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes"
  claim_id: "a7e0a43ec6"
  url_or_quote: "An unpatched flaw in VIS WorkOne, a Swiss time and expense application, is being exploited"
  summary: "No cited page calls the application or VIS Consulting AG Swiss (the NCSC post names only the vendor). Either drop 'Swiss' from the summary, or add https://vis-ag.ch/ as a corroborating source and say in the body that the vendor is VIS Consulting AG of Lenzburg with that citation."
- code: "F3"
  category: "claim-not-supported"
  class: "date"
  entry: "2027-01-01/zapier-employee-account-used-to-query-customer-zap"
  claim_id: "ff13c78840"
  url_or_quote: "event_date: \"2026-12-31\""
  summary: "2026-12-31 is the bulletin's publication date; the primary dates the incident itself: 'query customer records and Zap configuration data accessible through the tool between March 30 and July 27, 2026'. event_date takes the incident's date where the primary gives one. Fix: 2026-03-30 (start of the window) or 2026-07-27 (its end)."
- code: "F3"
  category: "claim-not-supported"
  class: "modality"
  entry: "2027-01-01/zapier-employee-account-used-to-query-customer-zap"
  claim_id: "62521d152d"
  url_or_quote: "Zapier is notifying organisations where it found such credentials"
  summary: "Dropped hedge (low severity): the page says 'We are directly notifying organizations where we have identified credentials that may have been entered directly into Zap steps.' Fix: 'where it identified credentials that may have been typed into steps'."
- code: "F11"
  category: "editorial-advisory"
  entry: "2027-01-01/vis-workone-unpatched-flaw-exploited-as-zero-day-exposes"
  url_or_quote: "that application's legitimate sign-ins should come from the WorkOne server's own addresses"
  summary: "'that application' has no antecedent in the Triage line, and a server behind NAT signs in to Entra from its public egress IP, not its 'own addresses', so comparing against the server's address would flag every sign-in. Fix: 'WorkOne's Entra sign-ins should come from the server's outbound (egress) IP, so one from elsewhere is the signal.'"
- code: "F11"
  category: "editorial-advisory"
  class: "actions"
  entry: "2027-01-01/zapier-employee-account-used-to-query-customer-zap"
  url_or_quote: "then check that service's activity logs from 30 March for unexpected API calls."
  summary: "actions[0] says 'that service' with no service named before it, and the clause restates the Detection line. Fix: 'then check the activity logs of each service it opens, from 30 March, ...', or end the action after 'paused and deleted Zaps included' and leave the log check to Detection."
- code: "F11"
  category: "editorial-advisory"
  entry: "2027-01-01/zapier-employee-account-used-to-query-customer-zap"
  url_or_quote: "or one from an unfamiliar client"
  summary: "Triage leans on 'unfamiliar client' with no baseline, and the bulletin gives none (it says only 'unexpected API calls or unauthorized access'). Fix: cut ', or one from an unfamiliar client'."
- code: "F11"
  category: "editorial-advisory"
  entry: "2027-01-01/zapier-employee-account-used-to-query-customer-zap"
  url_or_quote: "It disabled the access and now enforces SSO and multi-factor authentication without exceptions on internal analytics tools."
  summary: "Vendor-side hardening changes nothing a responder does or checks. Fix: keep 'It disabled the access' and cut the SSO/MFA clause."
```

## Retro

Scope was small and both pages were already cached; the cost was four web searches and three vendor-site fetches to settle the uncited word 'Swiss'.
A gate check for nationality or country adjectives in summaries and registry records against the cited page would have caught it before verification.

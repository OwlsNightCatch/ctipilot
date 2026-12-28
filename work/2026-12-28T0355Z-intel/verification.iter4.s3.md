**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:38:30Z · ended_at=2026-12-28T05:41:53Z · duration_seconds=203

## Verification report: 2026-12-28T0355Z-intel (iter4.s3, role confirmation)

### F8 Needs more research

#1 · 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer · "It took the platform offline for customers in every region and, in its 27 December update, planned restoration over 24 to 36 hours."
  The latest 27 December status update (19:00 EST, https://status.blackboard.com/incidents/c35ypdd8l8zq) says 'We have begun restoration of services for most customers ... we will restore Stage / Test environments first, followed by Production', and the 6:30pm ET letter says 'We have already begun restoration'; 'planned' is the earlier 13:06 EST state. An institution cannot tell that the window for the SAML change is now and that Test comes back first, where sign-in can be checked. Replace the clause with: Blackboard said on 27 December it had begun restoring most customers, test environments before production, and expected all services within 24 to 36 hours.
  class: date

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: date
  entry: 2026-12-28/blackboard-lms-unauthorised-access-to-some-customer
  url_or_quote: "It took the platform offline for customers in every region and, in its 27 December update, planned restoration over 24 to 36 hours."
  summary: "The latest 27 December status update (19:00 EST, https://status.blackboard.com/incidents/c35ypdd8l8zq) says 'We have begun restoration of services for most customers ... we will restore Stage / Test environments first, followed by Production', and the 6:30pm ET letter says 'We have already begun restoration'; 'planned' is the earlier 13:06 EST state. An institution cannot tell that the window for the SAML change is now and that Test comes back first, where sign-in can be checked. Replace the clause with: Blackboard said on 27 December it had begun restoring most customers, test environments before production, and expected all services within 24 to 36 hours."
```

## Retro

The status page extract drops every update's posted time, so which 27 December update said what took a raw-HTML timestamp grep; keeping the Posted lines in the extract would save it.

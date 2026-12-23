**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:02:29Z · ended_at=2026-12-23T05:06:41Z · duration_seconds=252

## Verification report: 2026-12-23T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- #10 (F8, Dicker Detection): confirmed fixed. The line now carries added or updated users, password resets and apps created since 18 December, each in the cited guide; a wording advisory on the log source remains.
- #11 (F11, Dicker antecedent): confirmed fixed. 'The intruder then used Dicker Data's delegated administrative access' matches the statement's 'our delegated administrative access'.
- #12 (F11, Dicker headline): confirmed fixed. 'Cloud distributor breach' is carried by the cited page's footer, which calls Dicker Data a 'cloud distributor'.
- #17 (F11, Ivanti techniques): confirmed fixed. T1552.008 is listed, and Microsoft's technique table maps the mailbox searches to it; all ten ids appear in that table.

### F11 Editorial / less-is-more flags

#1 · 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · claim 80adb82ca8 · "**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins, ... added or updated users and password resets, apps created since 18 December, admin role assignments, application secrets and consent events"
  The sentence names only sign-in logs, so the user, reset, role and consent events read as sign-in log searches. The guide puts them elsewhere: 'In the audit logs, review Add user, Update user and any password reset activity' and 'In the audit logs, review Add member to role'. Insert 'then in audit logs and the app registrations' before those items.
  class: scope

#2 · 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · claim de21918b0a · "with no evidence of data theft found so far"
  Relative status phrase. The statement says 'To date, we have found no evidence that data was stolen or lost' and its metadata shows a revision on 2026-12-22 (published 2026-12-20). Write 'as of 2026-12-22' in place of 'so far'.
  class: date

#3 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "CCB adds that Ivanti asks on-premises ITSM customers to suspend Anonymous User functionality and advises not to treat the lack of a notification as proof of being unaffected"
  'advises' can read as Ivanti's advice. CCB gives it in its own name: 'the CCB advises organisations not to treat the absence of a notification as confirmation that they are unaffected'. Write '..., and itself advises not to treat ...'.
  class: attribution

#4 · 2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer · "entities/registry.yaml actor:storm-3429: 'in Entra ID tenants since 2026-12-19'; incident:ivanti-itsm-cloud-credential-database-incident-2026-12: 'against Entra ID service principals from 2026-12-19'"
  Both records, not changed by this fire and shown on the entity pages, are superseded by the new section: Microsoft says 'Since December 18, 2026, Microsoft Defender Experts investigated a campaign' and dates the earliest sign-in to 18 December 08:13. Update both summaries to 2026-12-18 with the Microsoft post as the basis, if the fire's registry step allows it.
  class: date

### Verdict

CLEAN

Coverage: no missed angle found (the whole-run checks 19 and 20 belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: "F11"
  category: "editorial-advisory"
  class: "scope"
  entry: "2026-12-23/dicker-data-temporary-access-passes-delegated-admin"
  claim_id: "80adb82ca8"
  url_or_quote: "**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins, ... added or updated users and password resets, apps created since 18 December, admin role assignments, application secrets and consent events"
  summary: "The sentence names only sign-in logs, so the user, reset, role and consent events read as sign-in log searches. The guide puts them elsewhere: 'In the audit logs, review Add user, Update user and any password reset activity' and 'In the audit logs, review Add member to role'. Insert 'then in audit logs and the app registrations' before those items."
- code: "F11"
  category: "editorial-advisory"
  class: "date"
  entry: "2026-12-23/dicker-data-temporary-access-passes-delegated-admin"
  claim_id: "de21918b0a"
  url_or_quote: "with no evidence of data theft found so far"
  summary: "Relative status phrase. The statement says 'To date, we have found no evidence that data was stolen or lost' and its metadata shows a revision on 2026-12-22 (published 2026-12-20). Write 'as of 2026-12-22' in place of 'so far'."
- code: "F11"
  category: "editorial-advisory"
  class: "attribution"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  url_or_quote: "CCB adds that Ivanti asks on-premises ITSM customers to suspend Anonymous User functionality and advises not to treat the lack of a notification as proof of being unaffected"
  summary: "'advises' can read as Ivanti's advice. CCB gives it in its own name: 'the CCB advises organisations not to treat the absence of a notification as confirmation that they are unaffected'. Write '..., and itself advises not to treat ...'."
- code: "F11"
  category: "editorial-advisory"
  class: "date"
  entry: "2026-12-22/ivanti-suspends-its-cloud-itsm-after-attackers-took-customer"
  url_or_quote: "entities/registry.yaml actor:storm-3429: 'in Entra ID tenants since 2026-12-19'; incident:ivanti-itsm-cloud-credential-database-incident-2026-12: 'against Entra ID service principals from 2026-12-19'"
  summary: "Both records, not changed by this fire and shown on the entity pages, are superseded by the new section: Microsoft says 'Since December 18, 2026, Microsoft Defender Experts investigated a campaign' and dates the earliest sign-in to 18 December 08:13. Update both summaries to 2026-12-18 with the Microsoft post as the basis, if the fire's registry step allows it."
```

## Retro

The cached PDF bodies are one JSON blob with the text on one line, so reading the revised Xerox bulletin took two full dumps; a decoded .txt beside each PDF body would make it a grep.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:24:49Z · ended_at=2026-12-26T05:28:16Z · duration_seconds=207

## Verification report: 2026-12-26T0355Z-intel (iter4.s6, role confirmation)

### F18 Action-item discipline

#1 · 2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password · claim ed389dfd86 · "move 7.0 installations, now end of life, to 8.0.29 or 9.0.3; 7.0.23 closes CVE-2026-159120 only as a stopgap."
  A 7.0 installation cannot move to these releases as the action reads. MongoDB's upgrade page (https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/, read this pass) says "you must first ... upgrade to the latest available patch of your initial version" and for 7.0.x: "to the latest available patch version of 7.0. Then upgrade to the latest available version of 8.0" (9.0 only from 8.0). So 7.0.23 is the required first step, not an optional stopgap, and 9.0.3 is two further upgrades away. Fix, for example: "7.0 is end of life: upgrade to 7.0.23 (closes CVE-2026-159120), then on to 8.0.29" and add that page as a source.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found in this shard (whole-run checks 19 and 20 belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F18 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: "F18"
  category: "action-item-discipline"
  class: "actions"
  entry: "2026-12-26/cve-2026-155101-mongodb-ops-manager-unauthenticated-password"
  claim_id: "ed389dfd86"
  url_or_quote: "move 7.0 installations, now end of life, to 8.0.29 or 9.0.3; 7.0.23 closes CVE-2026-159120 only as a stopgap."
  summary: "A 7.0 installation cannot move to these releases as the action reads. MongoDB's upgrade page (https://www.mongodb.com/docs/ops-manager/current/tutorial/upgrade-ops-manager/, read this pass) says \"you must first ... upgrade to the latest available patch of your initial version\" and for 7.0.x: \"to the latest available patch version of 7.0. Then upgrade to the latest available version of 8.0\" (9.0 only from 8.0). So 7.0.23 is the required first step, not an optional stopgap, and 9.0.3 is two further upgrades away. Fix, for example: \"7.0 is end of life: upgrade to 7.0.23 (closes CVE-2026-159120), then on to 8.0.29\" and add that page as a source."
```

## Retro

The scope file does not say that an earlier fire dropped an item with a reopen condition; only coverage_lookup showed it for MongoDB.
An action that names a cross-branch upgrade needs the vendor upgrade-path page, which no scope page lists; one pointer in the composer brief to check it would save a fetch.

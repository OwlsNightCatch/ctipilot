**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:09:08Z · ended_at=2026-12-23T05:12:47Z · duration_seconds=219

## Verification report: 2026-12-23T0355Z-intel (iter4.s3, role post-fix)

### Deltas

- #6 BACS action repetition: confirmed fixed, the action now says 'during the holidays' once and ends at 'as BACS recommends and the two Basel cantons are doing'.
- #7 Dicker Detection log locations: applied, audit logs and app registrations are now named; authentication methods still sit under sign-in logs (new F11 below, advisory).
- #8 Dicker 'so far': confirmed fixed, now 'as of 2026-12-22', which the statement's modified date of 2026-12-22 supports.

### F11 Editorial / less-is-more flags

#1 · 2026-12-23/dicker-data-temporary-access-passes-delegated-admin · claim 0f306de726 · "**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins, unrecognised authentication methods including Temporary Access Passes, then, in audit logs and app registrations, ..."
  The iteration 3 fix moved users, resets, roles and apps to audit logs but still lists authentication methods under sign-in logs, and drops the guide's scope. The guide puts them at 'Entra ID › Users › select an administrator › Authentication methods': 'For every administrator, look for phones, devices, passkeys or a Temporary Access Pass that the person does not recognise.' Write 'on each administrator's authentication methods page, unrecognised methods including Temporary Access Passes'.
  class: scope

#2 · 2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms · "Relevance: a canton-owned energy group, and critical-infrastructure operators in Switzerland have had to report certain cyberattacks to BACS within 24 hours since April 2025"
  (pre-existing) A 'Relevance:' label is composition rationale in reader-facing text and is not one of the labelled lines. The sentence is untouched by this fire apart from the file's update; drop the word 'Relevance:' and keep the cited fact as an ordinary sentence.

### Verdict

CLEAN

Coverage: no missed angle found within this shard (whole-run checks 19 and 20 belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: scope
  entry: "2026-12-23/dicker-data-temporary-access-passes-delegated-admin"
  claim_id: "0f306de726"
  url_or_quote: "**Detection:** in Entra ID sign-in logs filter cross-tenant access type to service provider, and review unexpected Microsoft Azure CLI sign-ins, unrecognised authentication methods including Temporary Access Passes, then, in audit logs and app registrations, ..."
  summary: "The iteration 3 fix moved users, resets, roles and apps to audit logs but still lists authentication methods under sign-in logs, and drops the guide's scope. The guide puts them at 'Entra ID › Users › select an administrator › Authentication methods': 'For every administrator, look for phones, devices, passkeys or a Temporary Access Pass that the person does not recognise.' Write 'on each administrator's authentication methods page, unrecognised methods including Temporary Access Passes'."
- code: F11
  category: editorial-advisory
  entry: "2026-12-17/axpo-switzerland-s-largest-electricity-producer-confirms"
  url_or_quote: "Relevance: a canton-owned energy group, and critical-infrastructure operators in Switzerland have had to report certain cyberattacks to BACS within 24 hours since April 2025"
  summary: "(pre-existing) A 'Relevance:' label is composition rationale in reader-facing text and is not one of the labelled lines. The sentence is untouched by this fire apart from the file's update; drop the word 'Relevance:' and keep the cited fact as an ordinary sentence."
```

## Retro

The Xerox v8 bulletin caches as one JSON line, so each passage lookup meant reading the whole 20 K file; a line-split text copy of PDF bodies would let grep answer per claim.
Scope rows for class-sweep claims that no fix touched repeat work from earlier passes; a change marker per claim text would let a post-fix pass skip re-reading identical clauses.

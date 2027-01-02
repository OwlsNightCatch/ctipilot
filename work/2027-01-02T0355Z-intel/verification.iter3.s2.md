**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T05:46:24Z · ended_at=2027-01-02T05:50:17Z · duration_seconds=233

## Verification report: 2027-01-02T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 1 (PD takeaway cut): confirmed, no takeaway line remains.
- 2 (PD rotation): actions[1] no longer depends on the markers, confirmed; the Triage sentence the fix added states ProjectDiscovery's limit without its -code case (F3 on e873f8587b).
- 3 (PD Detection covers main): both lines confirmed to cover main; the File system bullet cites StepSecurity for 06:54 where it says 06:55 (F3 on 6f3b2d30e5).
- 4 (PD v10.5.6 test templates and off switch): confirmed fixed against StepSecurity.
- 14 (Foxit headline and summary): headline confirmed; the summary drops the Foxit limit on the sync secrets (F3 on 0dc9da6ca3).
- 15 (Foxit unauthorised sign-ins): confirmed restored, the 31 December notice carries it.
- 16 (Foxit eSign contact before reconnecting): confirmed, the 2 January page carries it.
- 18 (Foxit identity-provider credentials): confirmed fixed in the record summary.

### F3 Citation does not support the claim

#1 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim 0dc9da6ca3 · "summary: "The incident is not yet fully contained: delete every Entra ID sync secret and replace eSign API keys.""
  Foxit limits the deletion to its own sync: 'delete all client secrets used for Foxit directory sync, including older and replacement secrets'. 'every Entra ID sync secret' drops that limit and reads as every sync secret in the tenant, other applications' included. Fix: 'delete every Foxit directory-sync client secret'.
  class: scope

#2 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · claim a14ea1ae02 · "updates[2027-01-02].change.line: "Also revoke exposed Google, Okta and other identity-provider credentials and replace Foxit eSign API keys; ...""
  The 2 January page says 'If a credential may have been exposed, revoke it' and the status page speaks of 'potential exposure' of credentials 'including those associated with Microsoft, Google and Okta'. The line drops the hedge, so a team revokes only credentials known to be exposed, unlike actions[1] ('that may have been exposed'). Fix: 'Also revoke possibly exposed Google, Okta and other identity-provider credentials ...'.
  class: modality

#3 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim e873f8587b · "Triage: "only a scan with `-code` executes it. ProjectDiscovery limits rotation to logs with its hex dumps""
  The post-mortem names two cases: 'only in two cases. If a workflow log has any of the markers ... rotate every secret that job had access to. If you ran `v10.5.6` or `main` with `-code` in the window, rotate any secrets that were in that machine’s environment'. The sentence keeps only the log case, right after one about -code scans, and so contradicts actions[2]. Fix: 'For the Actions, ProjectDiscovery limits rotation to logs showing its markers'.
  class: scope

#4 · 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5 · claim 6f3b2d30e5 · "Detection: "v10.5.6 templates, or `main` synced 04:14 to 06:54 UTC on 1 January, ... ([StepSecurity, 2027-01-01](...))""
  StepSecurity, the bullet's only citation, gives 06:55 ('If you synced `main` between 04:14 and 06:55'; table 'nuclei-templates main 04:14 to 06:55'). 06:54 is ProjectDiscovery's figure. Fix: add the post-mortem citation to the bullet and keep 06:54, as Exposure and actions[2] do.
  class: date

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 0)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 27 in scope, 27 with a verdict row (F3 4, ok 23)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: "0dc9da6ca3"
  url_or_quote: 'summary: "The incident is not yet fully contained: delete every Entra ID sync secret and replace eSign API keys."'
  summary: "Foxit limits the deletion to its own sync: 'delete all client secrets used for Foxit directory sync, including older and replacement secrets'. 'every Entra ID sync secret' drops that limit and reads as every sync secret in the tenant, other applications' included. Fix: 'delete every Foxit directory-sync client secret'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  claim_id: "a14ea1ae02"
  url_or_quote: 'updates[2027-01-02].change.line: "Also revoke exposed Google, Okta and other identity-provider credentials and replace Foxit eSign API keys; ..."'
  summary: "The 2 January page says 'If a credential may have been exposed, revoke it' and the status page speaks of 'potential exposure' of credentials 'including those associated with Microsoft, Google and Okta'. The line drops the hedge, so a team revokes only credentials known to be exposed, unlike actions[1] ('that may have been exposed'). Fix: 'Also revoke possibly exposed Google, Okta and other identity-provider credentials ...'."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: "e873f8587b"
  url_or_quote: 'Triage: "only a scan with `-code` executes it. ProjectDiscovery limits rotation to logs with its hex dumps"'
  summary: "The post-mortem names two cases: 'only in two cases. If a workflow log has any of the markers ... rotate every secret that job had access to. If you ran `v10.5.6` or `main` with `-code` in the window, rotate any secrets that were in that machine’s environment'. The sentence keeps only the log case, right after one about -code scans, and so contradicts actions[2]. Fix: 'For the Actions, ProjectDiscovery limits rotation to logs showing its markers'."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2027-01-02/projectdiscovery-ci-compromise-signed-nuclei-templates-v10-5
  claim_id: "6f3b2d30e5"
  url_or_quote: 'Detection: "v10.5.6 templates, or `main` synced 04:14 to 06:54 UTC on 1 January, ... ([StepSecurity, 2027-01-01](...))"'
  summary: "StepSecurity, the bullet's only citation, gives 06:55 ('If you synced `main` between 04:14 and 06:55'; table 'nuclei-templates main 04:14 to 06:55'). 06:54 is ProjectDiscovery's figure. Fix: add the post-mortem citation to the bullet and keep 06:54, as Exposure and actions[2] do."
```

## Retro

The Yahoo extract of the Foxit 2 January release stops at 'Story Continues', so the figures and the eSign advice had to be grepped out of a 927 KB raw page; an extract that keeps the text after the break would save two calls.

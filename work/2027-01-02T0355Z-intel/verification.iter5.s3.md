**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2027-01-02T06:01:58Z · ended_at=2027-01-02T06:05:46Z · duration_seconds=228

## Verification report: 2027-01-02T0355Z-intel (iter5.s3, role confirmation)

### F11 Editorial / less-is-more flags

#1 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "revoke and replace every Foxit eSign API key and access token, contact Foxit before reconnecting it, confirm old ones no longer work"
  actions[1]: 'reconnecting it' has no antecedent (it follows 'API key and access token'). The release says 'Contact Foxit before reconnecting affected integrations'. Write 'before reconnecting the affected integration'.
  class: actions

#2 · 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets · "Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed, and eSign API users should revoke and replace keys and access tokens."
  The record summary omits a delta the section states: 'at least 114 have reported actual or attempted use' (the one sign of real use). Add it to updates[].summary, or leave as is.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: "revoke and replace every Foxit eSign API key and access token, contact Foxit before reconnecting it, confirm old ones no longer work"
  summary: "actions[1]: 'reconnecting it' has no antecedent (it follows 'API key and access token'). The release says 'Contact Foxit before reconnecting affected integrations'. Write 'before reconnecting the affected integration'."
- code: F11
  category: editorial-advisory
  entry: 2027-01-01/foxit-admin-console-flaw-exposed-entra-id-client-secrets
  url_or_quote: "Identity-provider credentials of an estimated 4,500 to 5,000 organisations may be exposed, and eSign API users should revoke and replace keys and access tokens."
  summary: "The record summary omits a delta the section states: 'at least 114 have reported actual or attempted use' (the one sign of real use). Add it to updates[].summary, or leave as is."
```

## Retro

The cached extract of the Foxit 2 January release stops at 'Story Continues', so the scope passages missed the 4,500-5,000, 114, 920 and 52 figures; they sit only in the raw page copy, which cost extra reads.
One change: let the extractor or claim ledger fall back to the raw page text when an extract ends at a continuation marker.

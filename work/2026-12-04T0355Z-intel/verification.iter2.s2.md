**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-04T04:48:39Z · ended_at=2026-12-04T04:53:46Z · duration_seconds=307

## Verification report: 2026-12-04T0355Z-intel (iter2.s2, role post-fix)

### Deltas

- 14 (F10 Acquia, run-record, low confidence): declined decision accepted; no Swiss or European Acquia customer is evidenced in my shard, reopen condition kept.
- 20 (Acronis exploited scope): confirmed fixed. Title and headline name the cPanel & WHM plugin as exploited and the Plesk extension as also affected; the Acronis advisory (fresh jina read 2026-12-04) names only cPanel & WHM deployments as exploited.
- 21 (Acronis as-of): confirmed fixed. as of 2026-12-04 is on the 1.9.4 no-fixed-build statement in summary, cves[].fixed and body; fresh read and the atom feed show no fixed 1.9.4 build.
- 23 (NFS2ROOT date): confirmed fixed. The paragraph names Red Hat's record re-read on 2026-12-04; a fresh read of the Red Hat JSON shows RHEL 6 kernel Not affected and OpenShift 4 and 5 CoreOS images Affected.
- 24 (Vaud redeems): confirmed fixed. Body says the operator redeems the resulting token; Huntress: The threat actor immediately redeemed that token, targeting the device registration service.
- 25 (Vaud summary attribution): confirmed fixed. Summary attributes the registered-device step to Huntress's separate November campaign with no Swiss victim named; Huntress page has no Swiss mention. One advisory F7 (low confidence) raised on update-versus-new.
- 26 (Vaud record summary): confirmed fixed. The record summary states the Huntress finding and nothing about the edit.

### F7 Drop

#1 · 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie · "Huntress reports, from its own managed identity telemetry, a separate November 2026 device-code phishing campaign that registered rogue Entra devices at 305 organisations"
  (low confidence) Check 10a asks whether the 2026-12-04 section is the same finding. The entry's own words call the Huntress material a separate campaign with no Swiss victim named, and Huntress says it has not tied the operations to a named actor, so it may belong as a distinct entry or a references[] link rather than an update that re-floats the Swiss Vaud entry at priority high. The section is labelled correctly and the delta (rogue device registration, PRT persistence, hunt recipe) is real and cited, so this is advisory only.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found in this shard (checks 19 and 20 belong to s1); no in-window duplicate for CVE-2026-87887 or the Huntress page beyond the entries under review
Claims: 31 in scope, 31 with a verdict row (ok 31)

### Findings summary (machine-readable)

```yaml
- code: F7
  category: drop
  class: scope
  entry: 2026-11-05/vaud-m365-device-code-phishing-campaign-romandie
  url_or_quote: "Huntress reports, from its own managed identity telemetry, a separate November 2026 device-code phishing campaign that registered rogue Entra devices at 305 organisations"
  summary: "(low confidence) Check 10a asks whether the 2026-12-04 section is the same finding. The entry's own words call the Huntress material a separate campaign with no Swiss victim named, and Huntress says it has not tied the operations to a named actor, so it may belong as a distinct entry or a references[] link rather than an update that re-floats the Swiss Vaud entry at priority high. The section is labelled correctly and the delta (rogue device registration, PRT persistence, hunt recipe) is real and cited, so this is advisory only."
```

## Retro

The Acronis page is a JS shell: the scope's cached-extract passages were empty and only the jina copy carries the text, so one fresh jina read was needed anyway.
Two of three entries are updated entries; the review files plus one grep per page covered the whole scope in about ten calls.

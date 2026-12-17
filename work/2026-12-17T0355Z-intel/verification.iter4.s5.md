**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:43:56Z · ended_at=2026-12-17T05:47:51Z · duration_seconds=235

## Verification report: 2026-12-17T0355Z-intel (iter4.s5, role post-fix)

### Deltas

- 13 (Barracuda summary, F14): confirmed fixed - summary now reads 'files or configuration changes an attacker may already have made', the page's own scope
- 14 (Barracuda immediate_action, F14): confirmed fixed - same page-scoped wording, no 'anything'
- 15 (Barracuda actions[1] and Defender takeaway, F14): confirmed fixed - both carry the page's scope; nothing new introduced
- 16 (Barracuda Detection, F3): confirmed fixed - 'Barracuda tells customers who observe unexpected files, unexpected scheduled tasks or unexplained gaps in the appliance logs to contact Barracuda Support' matches the page, and the contacting-customers clause matches 'Barracuda is contacting customers whose appliances show signs of compromise'

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The Barracuda Affected Products table (version and patch rows) is only in the raw html copy, not the extract; a ledger note pointing the cves[] row to it would save a grep.
none other: all 37 claims settled from six cached bodies plus one Nov advisory cross-check.

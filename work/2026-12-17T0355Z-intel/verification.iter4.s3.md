**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:43:56Z · ended_at=2026-12-17T05:48:53Z · duration_seconds=297

## Verification report: 2026-12-17T0355Z-intel (iter4.s3, role post-fix)

### Deltas

- 10 (CODESYS takeaway CERT@VDE citation): confirmed fixed. The clause now ends on VDE-2026-169, which carries the 3.5.22.50 and 4.24.0.0 (planned December 2026) remediation groups and the restrict-network-access mitigation; the Limes changelog clause after it carries the honeypot item and the two public PoCs.
- 11 (FortiWeb immediate_action and title widening): confirmed fixed. immediate_action, title, actions and the 2026-12-17 section now say affected builds whose GUI was reachable; Censys carries the reachable-GUI review advice and PSIRT the build table.
- 12 (CODESYS record summary adds the 0xFFFF service request): confirmed fixed. The record summary now lists the 0xFFFF request and the Zeek out-of-order-block alert, matching the section and the Limes detect page.

### Verdict

CLEAN

Coverage: whole-run checks 19 and 20 belong to shard s1; no missed angle found in this shard's three entries
Claims: 41 in scope, 41 with a verdict row (ok 41)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

none: the claim ledger and the page-by-page greps covered every row; the only extra reads were the raw CERT@VDE page (no CVSS or date on the cached copy) and the KEV one-call lookup.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T06:05:55Z · ended_at=2026-12-12T06:10:11Z · duration_seconds=256

## Verification report: 2026-12-12T0356Z-intel (iter8.s4, role post-fix)

### Deltas

- iter7 finding 4 (NetScaler Detection post-patch review sentence): confirmed fixed; the Detection line now reads crashes/restarts and management-plane access only, no compromise-path claim, and nothing new was introduced.

### F8 Needs more research

#1 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · "The bulletin states no exploitation, proof of concept or workaround"
  (low confidence) NCSC Switzerland's advisory (https://security-hub.ncsc.admin.ch/#/posts/13354, read via ncsc-csh post 13354) states 'Temporary: Citrix lists no workaround. Limiting the management interfaces (NSIP, SNIP or CLIP with management access, SVM management IP) to administrative networks reduces exposure to CVE-2026-141110 and CVE-2026-141121 only.' The entry cites that advisory but omits this interim measure for the critical SVM authentication bypass; the Detection line only watches management-plane access. Optional: one clause in Exposure or the takeaway attributing the restriction to NCSC-CH.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  url_or_quote: "The bulletin states no exploitation, proof of concept or workaround"
  summary: "(low confidence) NCSC Switzerland's advisory (https://security-hub.ncsc.admin.ch/#/posts/13354, read via ncsc-csh post 13354) states 'Temporary: Citrix lists no workaround. Limiting the management interfaces (NSIP, SNIP or CLIP with management access, SVM management IP) to administrative networks reduces exposure to CVE-2026-141110 and CVE-2026-141121 only.' The entry cites that advisory but omits this interim measure for the critical SVM authentication bypass; the Detection line only watches management-plane access. Optional: one clause in Exposure or the takeaway attributing the restriction to NCSC-CH."
```

## Retro

The shard held three entries and walked cleanly page by page; the scope's passages were enough for most claims, the NCSC-CH hub post needed the ncsc-csh recipe as the brief said.
The IIS record API output (msrc cve) carries no Security Updates table, so a claim about what the advisory table lists cannot be settled from it; none.

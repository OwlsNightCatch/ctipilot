**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:56:30Z · ended_at=2026-12-17T06:00:38Z · duration_seconds=248

## Verification report: 2026-12-17T0355Z-intel (iter6.s2, role confirmation)

### F14 Quantifier without source

#1 · 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol · claim ec0fcfdf28 · "for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships"
  (low confidence) 'only lever' is an exclusivity claim; VDE-2026-169 gives one Mitigation (restrict network access to the online protocol services) and a Remediation (4.24.0.0 planned for December 2026) but never says the restriction is the only available measure, and VIVAVIS (cited elsewhere) adds disabling the CODESYS service where unneeded. Fix: say 'the advisory's only mitigation until 4.24.0.0 ships' or drop 'only'.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 42 in scope, 42 with a verdict row (F14 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-01/codesys-control-cve-2026-127148-unauth-rce-online-protocol
  claim_id: "ec0fcfdf28"
  url_or_quote: "for the Linux, ARM and PLC-vendor runtimes that restriction is the only lever until version 4.24.0.0 ships"
  summary: "(low confidence) 'only lever' is an exclusivity claim; VDE-2026-169 gives one Mitigation (restrict network access to the online protocol services) and a Remediation (4.24.0.0 planned for December 2026) but never says the restriction is the only available measure, and VIVAVIS (cited elsewhere) adds disabling the CODESYS service where unneeded. Fix: say 'the advisory's only mitigation until 4.24.0.0 ships' or drop 'only'."
```

## Retro

Scope file is large (42 claims, ~500 lines) because of repeated mentions blocks; the page-grep walk made the pass cheap, no change needed.
none

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:09:08Z · ended_at=2026-12-23T05:13:08Z · duration_seconds=240

## Verification report: 2026-12-23T0355Z-intel (iter4.s5, role post-fix)

### Deltas

- 12 (CAREL, coordination with site operations): confirmed fixed in the update section and actions[0]; CAREL 26073 reads 'restrict network access in coordination with site operations and contact psirt@carel.com'. No new defect.
- 13 (CAREL, 'changes nobody made'): confirmed fixed; the Detection line reads 'set point, schedule or alarm changes nobody authorised'.
- 15 (Evidian, sourcing_note): confirmed fixed; it now says 'keeps its content behind a customer login', matching the page's 'This page is only available to logged-in users' and its public title.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The scope quoted raw PDF stream bytes as the passage for CAREL claim 4879d843d7; the decoded .pdf.txt beside it is what settled it. Matching passages against the .pdf.txt for PDF URLs would save the next pass a look.

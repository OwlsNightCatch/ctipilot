**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:15:36Z · ended_at=2026-12-23T05:18:24Z · duration_seconds=168

## Verification report: 2026-12-23T0355Z-intel (iter5.s2, role post-fix)

### Deltas

- #6 (F11, W3C schema/preset wording): confirmed fixed. The body now reads that the checker fetched and compiled any schema the `schema` and `preset` parameters named, matching the advisory's 'the checker fetched and compiled any schema named that way', and nothing new was introduced.

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 32 in scope, 32 with a verdict row (ok 32)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The CAREL PDF's `body` in the scope file is the raw PDF stream (428 KB of binary in the .extract.txt); the decoded text is in the `other` file (.pdf.txt), and reading `body` first cost a large useless read.
One change: for PDF pages, point `body` at the decoded .pdf.txt.

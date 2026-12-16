**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:37:52Z · ended_at=2026-12-16T05:42:33Z · duration_seconds=281

## Verification report: 2026-12-16T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 7 (Oracle F3, third-party rows): confirmed fixed; body now says mostly third-party and names BI Enterprise Edition (BI Platform Security), ASAP (Security) and Network Analytics Data Director (Security) as labelled only Security; 16 of 19 rows carry a library tag in the matrix.
- 21 (BTEE F16, routine to notable): confirmed; priority is notable and the entry names an actor, a CHF 2,500 demand and a shared-hosting mechanism, with Swiss public-sector data claimed.
- 22 (BTEE F11, reproducing to reporting): confirmed; sources[].publisher, evidence[].publisher and sourcing_note say reporting, no reproduc* left in the file.

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 41 in scope, 41 with a verdict row (ok 41)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

Counting the Oracle matrix rows needed a small parser over the cached body because the scope passages are word-overlap windows; a per-entry matrix tally helper would cut this.
none

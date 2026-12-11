**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:59:43Z · ended_at=2026-12-11T06:06:16Z · duration_seconds=393

## Verification report: 2026-12-11T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- iter3 #2 (N-able, changeable status without 'as of'): confirmed fixed. The 2026-12-11 section clause and the record summary both say 'as of 2026-12-09' for the missing indicator-of-compromise procedure; the cached page carries 'Update: December 9, 2026' with date_modified 2026-12-09 and the sentence 'N-able has not yet published a definitive indicator-of-compromise procedure for the new claims'.
- iter3 #14 (Fortinet, ENISA exploited-since statement): confirmed fixed. The sourcing_note now says the exploitation statement comes from Fortinet and that ENISA's record also lists it as exploited since 2026-12-09; EUVD-2026-152089 prints 'Exploited since Dec 9, 2026, 12:00:00 AM', the Fortinet advisory says 'found being exploited in the wild on FortiManager', and CISA's 2026-12-10 alert names no evidence. KEV recipe confirms CVE-2026-147577 and CVE-2026-136858 added 2026-12-10.

### Verdict

CLEAN

Coverage: no missed angle found (shard s2 reads updated entries only; whole-run checks 19 and 20 belong to shard s1)
Claims: 48 in scope, 48 with a verdict row (ok 48)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The N-able review view is 694 lines, 20 of them a 31-CVE frontmatter block that the diff already shows; a --diff-only flag for cves[] would save one 12K-token read.
Ubuntu's status table is 1,400 rows; an awk pass that carries the package name down each row answered four claims in one call, a ready-made 'distro table' grep recipe in the scope header would save that step.

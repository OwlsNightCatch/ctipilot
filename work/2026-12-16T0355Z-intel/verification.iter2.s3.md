**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:21:07Z · ended_at=2026-12-16T05:24:56Z · duration_seconds=229

## Verification report: 2026-12-16T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- 21 (F3 TeamViewer body hedge): confirmed fixed, body says 'code could run with the privileges of the TeamViewer service or daemon', matching the bulletin's 'could result in'
- 22 (F3 TeamViewer section hedge): confirmed fixed, the 2026-12-16 section keeps 'could run'
- 23 (F4 'unattended' in actions[0]): confirmed fixed, no 'unattended' anywhere in the entry
- 24 (F4 'unattended Host' in takeaway): confirmed fixed, takeaway attributes only urgent updating, LAN-only installs and stopping the applications to the bulletin
- 25 (F14 'needs only'): confirmed fixed, headline, summary, action and record summary state the bulletin's requirements (knows the ID, can initiate a connection); 15.84.7 qualified 'on desktop'
- 26 (F14 'all supported platforms'): confirmed fixed, summary says a fixed build for every client it names, which the fixed-versions table and the solutions text support
- 27 (F3 in-product-only scope): confirmed fixed, body names the Full Client of 14.7 and 13.2; the v15.64 rows carry no Info cell
- 28 (F3 revision): confirmed fixed, body, summary and record say last updated 2026-12-15 (raw page: Issue Date Dec 7, 2026, Last Update Dec 15, 2026)
- 29 (F8 declined, fixed builds off cves[].fixed): accepted, the table is long and cves[].fixed names the desktop build and points to it

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The pages: block gave the cached extract and raw file for every page, so one full read of each (two short pages) settled all 36 claims; no grep rounds were needed.
Checking the 15.84.2 versus earlier iOS build claim needed the prior run's audit files because the cache only holds the current bulletin; a scope note naming the earlier-state evidence would save the search.
none beyond that

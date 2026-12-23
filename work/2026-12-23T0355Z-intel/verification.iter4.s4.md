**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:09:08Z · ended_at=2026-12-23T05:13:25Z · duration_seconds=257

## Verification report: 2026-12-23T0355Z-intel (iter4.s4, role post-fix)

### Deltas

- #16 (Mirth Exposure, access-control extension): confirmed fixed; the Exposure line now carries the condition and matches CISA's 'Role Based Access Control extension (Mirth Connect only) is not installed or configured to limit API privileges'.
- #17 (Danfoss action, user accounts and password change): confirmed fixed; NCSC post 13054 carries 'user accounts' and CERT-FR's 'Rotate passwords and other secrets', and the addition introduced no new claim problem.

### F11 Editorial / less-is-more flags

#1 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · "factory-reset any Danfoss unit that may have been taken over and change all passwords before restoring access only through a VPN or protected network"
  Low severity. The CCB page the entry cites relays that 'attackers could potentially establish persistence that survives a factory reset or firmware update'; neither this recovery step nor the Defender takeaway says a reset or the 5.5.2 update may not evict (only the 2026-11-14 section does). Optional: add that hedge, attributed to CCB, to the Defender takeaway.
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (shard s4; whole-run checks belong to s1)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  url_or_quote: "factory-reset any Danfoss unit that may have been taken over and change all passwords before restoring access only through a VPN or protected network"
  summary: "Low severity. The CCB page the entry cites relays that 'attackers could potentially establish persistence that survives a factory reset or firmware update'; neither this recovery step nor the Defender takeaway says a reset or the 5.5.2 update may not evict (only the 2026-11-14 section does). Optional: add that hedge, attributed to CCB, to the Defender takeaway."
```

## Retro

Scope passages and the pages block were enough to settle nearly every claim from one read per page.
The CVE record time (19:59 UTC) had to be fetched by hand to confirm 'under 13 hours'; cve-record prints only the date.
Change: have cve-record print datePublished with its time.

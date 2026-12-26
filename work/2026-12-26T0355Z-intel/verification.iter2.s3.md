**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:09:22Z · ended_at=2026-12-26T05:12:25Z · duration_seconds=183

## Verification report: 2026-12-26T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- #44 authentik Exposure range: confirmed fixed (before 2026.5.9 and 2026.8.0 to 2026.8.6, EUVD-2026-167330 reads 'before 2026.5.9 and 2026.8.0 before 2026.8.7').
- #45 authentik summary precondition: confirmed fixed, matches GHSA-6v2c 'Anyone who can get such a source to issue a JWT with a username of their choice'.
- #46 authentik impersonation bound: confirmed fixed ('wherever that provider's tokens are accepted').
- #47 authentik verification: confirmed fixed (single-source with sourcing_note; both EUVD records read 'Assigner: VulnCheck' and reference the GHSA pages; A/2 consistent).
- #48 authentik detection sign: confirmed fixed ('turned into a service account', carried by GHSA-6v2c and EUVD-2026-167329).
- #52 ZeroTier event_date: confirmed fixed (2026-12-21, the notice's detection date).
- #53 ZeroTier reliability: confirmed fixed (B, credibility 2).
- #59 ZeroTier sourcing_note: confirmed fixed (fetch narration gone, 'Only ZeroTier's own account.').
- #60 ZeroTier repeated clause: confirmed, the recreate clause is gone from Detection; actions[1] keeps the one bounded customer-side check, which the compromise-check exception allows.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 37 in scope, 37 with a verdict row (ok 37)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The scope file and cached bodies were enough; all three entries settled from cache plus one fresh read of the ZeroTier notice.

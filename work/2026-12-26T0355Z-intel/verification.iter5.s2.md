**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-26T05:37:41Z · ended_at=2026-12-26T05:43:55Z · duration_seconds=374

## Verification report: 2026-12-26T0355Z-intel (iter5.s2, role post-fix)

### Deltas

- #2 Java4Shell F11: confirmed fixed; the Exposure sentence carries 'as of 26 December' and Ubuntu's rows show the three Pro-only fixes.
- #3 SEPPmail F11: confirmed fixed; the takeaway now states the notice's own sentence on older flaws and upgrading, nothing beyond it.
- #4 Elementor F11: confirmed fixed; the section no longer repeats the Triage indicator, and SecurityWeek carries the backdoor check.
- #17 Docusnap F8: confirmed fixed; the advisory carries the OnlineDiscovery SignalR step and the DBG_ prefix that skips encryption.
- #18 Docusnap F8: confirmed fixed; the RedTeam blog carries the privileged AD account and LegacyAuthEnabled (one advisory wording note below).
- #19 RSA F11: confirmed fixed; the sentence names what predates what, and the advisory shows Last Modified 2026-11-16 (WebFetch).
- #20 RSA F11: confirmed fixed; the takeaway is gone.
- #21 MongoDB F18: confirmed fixed; the upgrade guide gives 7.0 to latest 7.0 patch then 8.0, 9.0 from 8.0, and the release notes mark 7.0 end of life with 7.0.23 final.

### F11 Editorial / less-is-more flags

#1 · 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command · "leave `LegacyAuthEnabled` off (actions[0]) and 'leave that setting off' (Exposure)"
  (low confidence) 'Leave ... off' tells the reader the setting is off already. The cited RedTeam blog says only that the new per-discovery keys 'can be disabled with `LegacyAuthEnabled`' and states no default. Write 'check that `LegacyAuthEnabled` is off' in both places.
  class: fix

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 31 in scope, 31 with a verdict row (ok 31)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-12-26/cve-2026-108172-docusnap-server-unauthenticated-command
  url_or_quote: "leave `LegacyAuthEnabled` off (actions[0]) and 'leave that setting off' (Exposure)"
  summary: "(low confidence) 'Leave ... off' tells the reader the setting is off already. The cited RedTeam blog says only that the new per-discovery keys 'can be disabled with `LegacyAuthEnabled`' and states no default. Write 'check that `LegacyAuthEnabled` is off' in both places."
```

## Retro

The RSA community article is a script shell: the cached body and jina copy hold no article text, so the claim needed two WebFetch reads; storing the composer's WebFetch text in the body cache would remove them.

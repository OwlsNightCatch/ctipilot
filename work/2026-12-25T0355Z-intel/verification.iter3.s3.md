**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T05:01:57Z · ended_at=2026-12-25T05:05:32Z · duration_seconds=215

## Verification report: 2026-12-25T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- 1 (RailAway sender): confirmed fixed; the Exposure line says 'RailAway has informed' and blue News says 'RailAway a directement averti les clients concernés'.
- 13 (CleverReach headline): confirmed fixed; 'change passwords and keys', nothing new introduced.
- 14 (registry key): declined as permanent; not re-raised, the display name and summary match the notice.
- 18 (Apple summary, unfixed stranger bug): confirmed fixed; the summary carries it and Calif says it still works on 27.3.1.
- 20 (Apple antecedent): confirmed fixed; 'gives the flaw, CVE-2026-114015, 8.1' matches the EUVD record.

### F11 Editorial / less-is-more flags

#1 · 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned · "**Exposure:** Apple devices below iOS and iPadOS 27.3.1 or 18.7.13, iPadOS 26.7.5 or 17.7.12, macOS 27.3.1, 26.7.5, 15.8.5 or 14.8.10, tvOS and visionOS 27.3.1, or watchOS 27.3.1 and 26.6.2"
  Minor inventory gap. The cited EUVD record (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-163443) also lists 'Apple HomePod <27.3.1', 'Apple HomeView Software <27.3.1' and 'Apple Safari <27.3.1', which the Exposure line leaves out (the body names HomePod software and Safari without a version). If edited, append 'HomePod and HomeView software and Safari 27.3.1'.
  class: version

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: version
  entry: 2026-12-25/cve-2026-114015-apple-tls-certificate-flaw-turned
  url_or_quote: "**Exposure:** Apple devices below iOS and iPadOS 27.3.1 or 18.7.13, iPadOS 26.7.5 or 17.7.12, macOS 27.3.1, 26.7.5, 15.8.5 or 14.8.10, tvOS and visionOS 27.3.1, or watchOS 27.3.1 and 26.6.2"
  summary: "Minor inventory gap. The cited EUVD record (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-163443) also lists 'Apple HomePod <27.3.1', 'Apple HomeView Software <27.3.1' and 'Apple Safari <27.3.1', which the Exposure line leaves out (the body names HomePod software and Safari without a version). If edited, append 'HomePod and HomeView software and Safari 27.3.1'."
```

## Retro

none: every page was cached and small; the only extra calls were one KEV/CVE-record lookup and one search for other CleverReach accounts.

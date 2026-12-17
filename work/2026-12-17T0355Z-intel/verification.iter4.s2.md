**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:43:56Z · ended_at=2026-12-17T05:47:22Z · duration_seconds=206

## Verification report: 2026-12-17T0355Z-intel (iter4.s2, role post-fix)

### Deltas

- 2 F14 Cisco Detection (Censys clause): confirmed fixed. The Detection line now states the Censys sentence as Censys's own (upgrading closes the flaw but does not remove an attacker; a device that ran a vulnerable release with SSL VPN or IKEv2 client services enabled should be investigated as potentially compromised) and the page carries both halves.

### F11 Editorial / less-is-more flags

#1 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · "what the attacks achieved ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html)) ."
  stray space before the closing full stop of the first body paragraph; cosmetic only, remove the space

### Verdict

CLEAN

Coverage: no missed angle found (shard s2, whole-run checks belong to s1)
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  url_or_quote: "what the attacks achieved ([The Hacker News, 2026-12-17](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html)) ."
  summary: "stray space before the closing full stop of the first body paragraph; cosmetic only, remove the space"
```

## Retro

Scope passages for the Oracle count claims did not show the matrices; recounting 31 rows and 27 CVEs needed a small script over the cached extract, a pre-computed count would save a call.
none otherwise

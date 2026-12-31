**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T06:01:25Z · ended_at=2026-12-28T06:10:24Z · duration_seconds=539

## Verification report: 2026-12-28T0355Z-intel (iter6.s1, role confirmation)

### F8 Needs more research

#1 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "on self-hosted Hudu, unfamiliar API activity in the web server or reverse proxy access logs"
  (low confidence) The Detection bullet's self-hosted clause leans on 'unfamiliar' with no baseline (the word is Hudu's own: 'review them for unfamiliar API activity'). The bullet's first clause, 'password reads through MSPbots API keys', may already supply the sign, hence low confidence. Cheap fix: write 'API activity by the MSPbots key, above all password reads, in the web server or reverse proxy access logs' and drop 'unfamiliar'. Affects only how a hunter runs the search.

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 34 in scope, 34 with a verdict row (ok 34)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: "on self-hosted Hudu, unfamiliar API activity in the web server or reverse proxy access logs"
  summary: "(low confidence) The Detection bullet's self-hosted clause leans on 'unfamiliar' with no baseline (the word is Hudu's own: 'review them for unfamiliar API activity'). The bullet's first clause, 'password reads through MSPbots API keys', may already supply the sign, hence low confidence. Cheap fix: write 'API activity by the MSPbots key, above all password reads, in the web server or reverse proxy access logs' and drop 'unfamiliar'. Affects only how a hunter runs the search."
```

## Retro

The run-record checks cost the most: its counts and drop reasons point into probe.json, the CVE stream and prior fires' files with no index of where each is proved.
A per-note evidence pointer (file or URL behind each factual note line) in the brief would cut the shard s1 note check to a few reads.

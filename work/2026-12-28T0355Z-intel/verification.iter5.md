**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:54:48Z · ended_at=2026-12-28T05:59:22Z · duration_seconds=274

## Verification report: 2026-12-28T0355Z-intel (iter5, role post-fix)

### Deltas

- 1 (adesso): fixed. The body carries adesso's statement on internal systems and other units' instances plus the notification sentence, both on the release; heise is gone from sources and sourcing_note.
- 2 (MSPbots, self-hosted Hudu logs): fixed. Detection bullet and actions[2] name the web server or reverse proxy access logs, which Hudu's notice carries; see the low-confidence note on the word 'unfamiliar'.
- 3 (Pexip, Proxying Edge Nodes): fixed. Stated as Pexip's recommendation, matching the deployment page.
- 4 (Pexip, CERT-Bund sentence): fixed. It closes the paragraph and names no second set of three.
- 5 (Basware Exposure line): fixed.
- 6 (Basware disruption, declined): agreed. No page the entry cites states a disruption.
- 7 (Blackboard restoration): fixed. The status page's 27 December 19:00 EST update carries the sentence; read fresh.
- 8 (Halo WAF conditions): fixed. Block mode, capitalisation and direct access match Field Effect.
- 9 (Danfoss Strict mode): fixed. The advisory lists Strict mode under Mitigations and says the disable option will be removed; update log 22 December.
- 10 (Halo T1059.003): fixed. Huntress names cmd.exe.
- 11 (NemesIIS actor key, declined): agreed. The INC claim concerns the victim incident, not exploitation of the flaw.

### F8 Needs more research

#1 · 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s · "on self-hosted Hudu, unfamiliar API activity in the web server or reverse proxy access logs"
  (low confidence) The Detection bullet added in the last fix leans on 'unfamiliar' and states no baseline. Hudu's page uses the same word ('review them for unfamiliar API activity') and gives no baseline either. The bullet's first half (password reads through MSPbots API keys) already is a sign, so this is advisory. If changed: 'on self-hosted Hudu, API activity from 23 December that no current integration accounts for, in the web server or reverse proxy access logs'.

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks are not run on a post-fix pass)
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  entry: 2026-12-28/mspbots-breach-attackers-used-the-automation-vendor-s
  url_or_quote: "on self-hosted Hudu, unfamiliar API activity in the web server or reverse proxy access logs"
  summary: "(low confidence) The Detection bullet added in the last fix leans on 'unfamiliar' and states no baseline. Hudu's page uses the same word ('review them for unfamiliar API activity') and gives no baseline either. The bullet's first half (password reads through MSPbots API keys) already is a sign, so this is advisory. If changed: 'on self-hosted Hudu, API activity from 23 December that no current integration accounts for, in the web server or reverse proxy access logs'."
```

## Retro

Scope was small and the passages pointed at the right text; long single-line page extracts broke the multi-page grep with a BrokenPipeError when piped to head, so several pages had to be re-read by line range. Keep one page per grep call without head.

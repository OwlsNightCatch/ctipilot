**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:33:10Z · ended_at=2026-12-17T05:36:35Z · duration_seconds=205

## Verification report: 2026-12-17T0355Z-intel (iter3.s5, role post-fix)

### Deltas

- 16 (Redis F8, partial): confirmed. actions[0] and the takeaway now carry the StepSecurity keyring path, rpm --import, the pin-or-mirror advice and the 'until Redis says whether the key was exposed' limit; each is on the StepSecurity page (TL;DR item 1 and the 'We found no sign the key has been misused' paragraph). The old key fingerprint is a pointer to StepSecurity (page prints it in TL;DR item 1), a declared choice. Redis's own page was re-read fresh: still the 18:00 UTC update, no newer revision.
- 25 (Dirty Wrap F8, applied): confirmed. cves[].fixed lists 6.1.195, 6.6.165, 6.12.122, 6.18.68, 7.3.9 released 2026-12-14 and 7.4-rc6 on 2026-12-06, matching the THN table, the agus.red timeline and the CVE record's affected-range lines (6.1.195, 6.6.165, 6.12.122, 6.18.68 listed, two more cut off).
- 26 (Dirty Wrap F11, low confidence, applied): confirmed. Summary says 'One of the discoverers', the source label reads 'one of the discoverers', the sourcing_note says 'the exploit author's own account'; agus.red Credits lists Zeng, Tsalolikhin and Niccolini as discoverers and Niccolini as exploit developer. No new defect introduced.

### F3 Citation does not support the claim

#1 · 2026-12-17/redis-development-systems-compromised-secret-dumping-github · claim 840e9fb536 · "(low confidence) 'Aikido assesses that the workflows likely ran and that the actor obtained the secrets' vs https://www.aikido.dev/blog/redis-github-accounts-compromised"
  (low confidence) The entry hedges only the first clause. Aikido's Summary section reads 'We assess that the workflows likely ran and that the threat actor likely obtained the secrets (see below)' and its description 'We assess credentials were likely taken'. Its Assessment heading text drops the second 'likely' ('...and that the threat actor obtained the secrets, based on four factors'), so the page is itself uneven. Suggest 'likely ran and likely obtained the secrets' to keep the hedge on the claim the page hedges most often.
  class: modality

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 33 in scope, 33 with a verdict row (F3 1, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-17/redis-development-systems-compromised-secret-dumping-github
  claim_id: "840e9fb536"
  url_or_quote: "(low confidence) 'Aikido assesses that the workflows likely ran and that the actor obtained the secrets' vs https://www.aikido.dev/blog/redis-github-accounts-compromised"
  summary: "(low confidence) The entry hedges only the first clause. Aikido's Summary section reads 'We assess that the workflows likely ran and that the threat actor likely obtained the secrets (see below)' and its description 'We assess credentials were likely taken'. Its Assessment heading text drops the second 'likely' ('...and that the threat actor obtained the secrets, based on four factors'), so the page is itself uneven. Suggest 'likely ran and likely obtained the secrets' to keep the hedge on the claim the page hedges most often."
```

## Retro

Scope claims were few (33) but the pre-located passages were sentence windows, so I read the four cached bodies whole once instead of per-claim greps; that cost the least.
A post-fix scope could name which sibling claims share the page's own hedged and unhedged wordings (the Aikido Summary versus Assessment) so the modality check is one lookup.

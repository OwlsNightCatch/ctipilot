**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:56:44Z · ended_at=2026-12-29T06:01:55Z · duration_seconds=311

## Verification report: 2026-12-29T0355Z-intel (iter4.s1, role post-fix)

### Deltas

- #1 HaloPSA clean-result bullet: confirmed fixed. It now matches Halo's guide (can delete what it created and put settings back; request logs untouched).
- #2 HaloPSA Triage: confirmed fixed. The non-browser client and 2xx conditions match Halo's guide.
- #4 HaloPSA record summary: confirmed fixed. Exploitation is tied to CVE-2026-160777 only; CVE-2026-160778 is listed as also fixed.
- #5 HaloPSA update section: confirmed fixed. CVE-2026-160777 is named as the exploited flaw, and both VulnCheck pages carry the fixed builds.
- #9 Ansible actions[0]: the git tag or release fallback is confirmed against StepSecurity Step 2. The reworded escalation clause now covers collections only, not the role check (finding #1 below).
- #10 SonicWall summary: confirmed fixed. OS takeover is its own clause, limited to reachable SSH, with the advisory's 'may'.
- #12 Unit 42 techniques: confirmed. T1496.001 is present, is an active id (Compute Hijacking), and the page states GPU mining; the body needed no change.

### F18 Action-item discipline

#1 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim b3f43cd502 · "Check each role came from the repository you expect, and compare collection archive SHA-256 checksums ...; where a collection with an unexplained difference ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach."
  actions[0] asks for a role check but gives a failed one no consequence: escalation covers only 'a collection with an unexplained difference'. StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) Step 4 'Check that each role you installed came from the repository you expect', Step 5 'If anything does not match, treat every host that automation ran against as in scope'. Fix: 'where a collection with an unexplained difference, or a role from an unexpected repository, ran, treat those hosts as potentially compromised and rotate ...'.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found (post-fix pass: whole-run checks 19 and 20 not run)
Claims: 38 in scope, 38 with a verdict row (F18 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "b3f43cd502"
  url_or_quote: "Check each role came from the repository you expect, and compare collection archive SHA-256 checksums ...; where a collection with an unexplained difference ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach."
  summary: "actions[0] asks for a role check but gives a failed one no consequence: escalation covers only 'a collection with an unexplained difference'. StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) Step 4 'Check that each role you installed came from the repository you expect', Step 5 'If anything does not match, treat every host that automation ran against as in scope'. Fix: 'where a collection with an unexplained difference, or a role from an unexpected repository, ran, treat those hosts as potentially compromised and rotate ...'."
```

## Retro

Piping 'fetch_source.py --grep' into head ends in a BrokenPipeError line on long pages; exiting quietly would save the noise.
Nothing else slowed the pass.

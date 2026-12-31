**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T06:06:13Z · ended_at=2026-12-29T06:09:42Z · duration_seconds=209

## Verification report: 2026-12-29T0355Z-intel (iter5, role fix-check)

### Deltas

- #1 F18 Ansible actions[0]: the role-repository case now escalates, confirmed against StepSecurity steps 4 and 5; the rewrite dropped 'unexplained' from the escalation (finding #1).
- #2 F3 Berikon first sentence: confirmed fixed, the 23 December notice states the attack was targeted and lists the e-mail directories, user accounts and invoice data; the second sentence's 27 December citation still carries its facts.
- #3 F11 PaperCut actions[2]: confirmed fixed, the bulletin says 'Unfamiliar accounts, names that mimic an administrator's'.
- #4 F11 W3C record summary: confirmed fixed; CVE id, critical rating and 26.12.22 match the GHSA advisory and the section.

### F3 Citation does not support the claim

#1 · 2026-12-29/ansible-galaxy-compromised-through-a-zero-day · claim 86c308ac9f · "Where a mismatch ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach."
  The iteration 4 fix dropped the condition "unexplained" (the earlier wording was "a collection with an unexplained difference", and the remediation record says that was meant to stay). Lava (https://lava.security/blog/ansible-galaxy-compromise) says "A different checksum does not always mean tampering, because repackaging the same files can change it as well" and "If you cannot explain it, treat the systems where the collection ran as potentially compromised". The fallback comparison in this action also shows benign differences: StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) "All matched, except files that are generated at build time (`MANIFEST.json`, `FILES.json`)". As written, a responder rotates credentials on any difference. Fix (one word): "Where an unexplained mismatch ran, treat those hosts ...".
  class: actions

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 0)

Coverage: no missed angle found
Claims: 18 in scope, 18 with a verdict row (F3 1, ok 17)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: actions
  entry: 2026-12-29/ansible-galaxy-compromised-through-a-zero-day
  claim_id: "86c308ac9f"
  url_or_quote: "Where a mismatch ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach."
  summary: 'The iteration 4 fix dropped the condition "unexplained" (the earlier wording was "a collection with an unexplained difference", and the remediation record says that was meant to stay). Lava (https://lava.security/blog/ansible-galaxy-compromise) says "A different checksum does not always mean tampering, because repackaging the same files can change it as well" and "If you cannot explain it, treat the systems where the collection ran as potentially compromised". The fallback comparison in this action also shows benign differences: StepSecurity (https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure) "All matched, except files that are generated at build time (`MANIFEST.json`, `FILES.json`)". As written, a responder rotates credentials on any difference. Fix (one word): "Where an unexplained mismatch ran, treat those hosts ...".'
```

## Retro

The W3C post is walled to the direct transport and not cached, so its three claims needed two WebFetch calls; caching the body the composer read would avoid that.

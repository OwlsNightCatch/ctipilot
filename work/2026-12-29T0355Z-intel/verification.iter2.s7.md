**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:35:38Z · ended_at=2026-12-29T05:38:22Z · duration_seconds=164

## Verification report: 2026-12-29T0355Z-intel (iter2.s7, role post-fix)

### Deltas

- 58 (SOGo nginx rule description): confirmed fixed; the Detection bullet matches all three rules of the release, query-string split and encoded slash in the first segment included.
- 59 (SKIP_SOGO apply command): fixed in actions[1]; the same omission still stands in immediate_action (finding #1).
- 60 (apply step for password change and nginx rules): confirmed fixed in actions[0] and actions[1]; the takeaway no longer stands.
- 61 (Dovecot baseline): confirmed fixed in the Detection bullet and actions[2]; The Hacker News names localhost and the SOGo container.
- 62 (SOGo outside mailcow): confirmed fixed; The Hacker News says those servers have no fixed release from the maintainer.
- 67 (repeated takeaway): confirmed removed.
- 70 (Datasport uncited paragraph): confirmed fixed; the cited notice carries every fact of the paragraph.
- 76 (ActiveMQ title wording): confirmed fixed; matches the advisory's 'does not sufficiently restrict'.
- 77 (ActiveMQ detection): confirmed fixed; port 61614 is the port of the connector line The Hacker News reports.

### F18 Action-item discipline

#1 · 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported · claim 7078b13085 · "Update to 2026-12b now, or set SKIP_SOGO=y until you can."
  immediate_action gives the interim workaround without the command that applies it. The release says "Set `SKIP_SOGO=y` in `mailcow.conf` and run `docker compose up -d`", and actions[1] already carries it after iteration 1's fix, which did not reach this field. A reader who follows only immediate_action edits mailcow.conf and stays exposed. Fix: "or set SKIP_SOGO=y and run docker compose up -d until you can."
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 0)

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 42 in scope, 42 with a verdict row (F18 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-29/sogo-in-mailcow-unauthenticated-file-read-reported
  claim_id: "7078b13085"
  url_or_quote: "Update to 2026-12b now, or set SKIP_SOGO=y until you can."
  summary: >
    immediate_action gives the interim workaround without the command that applies it. The release says "Set `SKIP_SOGO=y` in
    `mailcow.conf` and run `docker compose up -d`", and actions[1] already carries it after iteration 1's fix, which did not
    reach this field. A reader who follows only immediate_action edits mailcow.conf and stays exposed. Fix: "or set
    SKIP_SOGO=y and run docker compose up -d until you can."
```

## Retro

The scope's changed/remediated marking was accurate; one fix had not propagated to the sibling field immediate_action, which a same-fact sweep in the remediation step would have caught.

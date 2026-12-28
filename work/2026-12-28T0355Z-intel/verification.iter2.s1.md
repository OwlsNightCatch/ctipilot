**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:23:37Z · ended_at=2026-12-28T05:26:48Z · duration_seconds=191

## Verification report: 2026-12-28T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 2 (run note, Pexip late coverage): confirmed fixed. The 12-24 bodies ledger shows the bulletin fetched 2026-12-24T04:06:25Z and that fire's S1 filed Pexip as patch cycle.
- 3 (Halo actions[1], isolate and rebuild): confirmed fixed; Huntress and The Hacker News carry both steps.
- 6 (Halo 'proves nothing'): confirmed fixed, now 'does not rule them out' as Huntress says.
- 7 (Halo T1070.004): confirmed fixed; Huntress step 7 'The exploit deletes its own staged files'.
- 29 (adesso routine and compressed): applied (routine, two sentences plus relevance ground and takeaway), but the compression dropped the 'preliminary' hedge on the 18 December date: see the F3.
- Changed run notes (late coverage, single-source, backlog): consistent with the files on disk.

### F3 Citation does not support the claim

#1 · 2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house · claim b927196312 · "first activity was 18 December, and the data taken is under review"
  adesso's statement hedges the date: "Vorläufige Auswertungen der Protokolle und Logs weisen auf erste Aktivitäten am 18. Dezember hin" (preliminary log analysis points to first activity on 18 December); heise repeats "weisen demnach ... hin". The compression for delta 29 turned it into a flat fact (the iteration 1 text read "Preliminary log analysis puts first activity on 18 December"). Fix: "preliminary log analysis points to first activity on 18 December".
  class: modality

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 0)

Coverage: no missed angle found (whole-run checks not run in a post-fix pass)
Claims: 34 in scope, 34 with a verdict row (F3 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/adesso-se-intruders-reached-its-jira-confluence-and-in-house
  claim_id: "b927196312"
  url_or_quote: "first activity was 18 December, and the data taken is under review"
  summary: "adesso's statement hedges the date: \"Vorläufige Auswertungen der Protokolle und Logs weisen auf erste Aktivitäten am 18. Dezember hin\" (preliminary log analysis points to first activity on 18 December); heise repeats \"weisen demnach ... hin\". The compression for delta 29 turned it into a flat fact (the iteration 1 text read \"Preliminary log analysis puts first activity on 18 December\"). Fix: \"preliminary log analysis points to first activity on 18 December\"."
```

## Retro

Halo status page is living: the cached copy (05:08Z) already held a 05:02 update the entry does not mention, so a fresh read was needed to confirm no fixed version was named.

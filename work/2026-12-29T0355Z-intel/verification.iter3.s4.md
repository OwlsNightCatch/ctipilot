**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-29T05:48:46Z · ended_at=2026-12-29T05:52:41Z · duration_seconds=235

## Verification report: 2026-12-29T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- #3 (PaperCut F8, joint upgrade): confirmed fixed. actions[0] says Application Server and Site Servers together on one release branch, as the bulletin's steps to upgrade do; secondary print servers are listed.
- #4 (PaperCut F11, internet block scope): confirmed fixed. immediate_action states the block before the suspected-server split.
- #5 (PaperCut F11, signs list): confirmed fixed. actions[2] carries changed administrator rights and changed settings.
- #19 (Berikon F11, attribution): confirmed fixed. Summary says the commune of Berikon says; the registry record cites Gemeinde Berikon.
- #24 (F5 F8, record summary): confirmed fixed. The record summary ends with ENISA's 2026-12-05 date replacing 2024-12-05 (the CHECK flag saw only the truncated opening).
- #25 (F5 F3, mitigation sentence): confirmed fixed. The sentence sits before the Lupovis citation and the page carries it.
- #27 (F5 F11, evidence quote): confirmed fixed. The new quote is a whole sentence, verbatim on the Lupovis page.
- #28 (F5 F11, date of reading): confirmed fixed. Section says as read on 29 December.
- #33 (SOGo F18, command): confirmed fixed. immediate_action carries docker compose up -d, as the mailcow release and The Hacker News give it.

### F11 Editorial / less-is-more flags

#1 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 78c9f1ff27 · "restore a clean earlier backup"
  Two bulletin qualifiers are compressed away in actions[2]. The page says to restore 'a clean backup taken before any suspicious behavior was detected' (the previous action said 'from before the suspicious behaviour'), and names 'Unexpected plug-ins in server/lib-ext/ (this directory usually contains no *.jar files for most installs)', while the action lists any '.jar files'. Fix: 'unexpected .jar files in server/lib-ext/' and 'restore a clean backup from before the suspicious behaviour'.
  class: actions

### Verdict

CLEAN

Coverage: no missed angle found (coverage checks belong to shard s1; none surfaced in the pages read for this shard)
Claims: 38 in scope, 38 with a verdict row (ok 38)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "78c9f1ff27"
  url_or_quote: "restore a clean earlier backup"
  summary: "Two bulletin qualifiers are compressed away in actions[2]. The page says to restore 'a clean backup taken before any suspicious behavior was detected' (the previous action said 'from before the suspicious behaviour'), and names 'Unexpected plug-ins in server/lib-ext/ (this directory usually contains no *.jar files for most installs)', while the action lists any '.jar files'. Fix: 'unexpected .jar files in server/lib-ext/' and 'restore a clean backup from before the suspicious behaviour'."
```

## Retro

The scope's passages for the PaperCut frontmatter rows point to eSentire and the advance notice, while the 29 December bulletin carries every one of them; preferring the entry's primary for passage location would save the extra reads.

**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-15T05:18:04Z · ended_at=2026-12-15T05:23:34Z · duration_seconds=330

## Verification report: 2026-12-15T0355Z-intel (iter4.s3, role post-fix)

### Deltas

- 2 (Popup Maker entities/references): confirmed fixed. entities holds only incident:popup-maker-notification-feed-compromise-2026-12, references[] carries the ExtendThemes entry, and the body says Wordfence has no evidence tying the two to one actor, as the page's 'we do not currently have evidence attributing both incidents to the same actor' states.
- 8 (Booba, ransomware.live date): confirmed fixed. The 21 November discovery is cited to Inside IT (paywalled article text read from the raw page JSON: 'hat am 21. November einen Angriff entdeckt'), the ransomware.live comparison is its own sentence cited to Nau.ch ('Donnerstagmorgen' listing, 'am Mittwoch Ziel eines Hackerangriffs', article dated 2026-12-11).
- 9 (Booba, Unit 42 bounds): confirmed fixed. The section now reads 'researchers found no public affiliate recruitment posts, dark web forum presence or Telegram channels tied to the group', matching Unit 42's bounds and attribution.

### Verdict

CLEAN

Coverage: no missed angle found (shard s3 does not own the whole-run checks)
Claims: 35 in scope, 35 with a verdict row (ok 35)

### Findings summary (machine-readable)

```yaml
[]
```

## Retro

The Inside IT cached extract is the paywall teaser; the article text sits only in the raw page's embedded JSON (line 17 of the html.txt), so the scope's passages and mentions rows showed 0 hits for restore/ransom/demand. A scope note 'paywalled: read the raw body JSON' on pages whose extract ends in a subscription block would save the first-look detour.

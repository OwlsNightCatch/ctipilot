**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:59:08Z · ended_at=2026-12-16T06:04:50Z · duration_seconds=342

## Verification report: 2026-12-16T0355Z-intel (iter5.s2, role post-fix)

### Deltas

- 1 (wastewater Exposure line, entry route): confirmed fixed. It now reads 'the plant and its canton are not named and the entry route is unknown', matching 20 Minuten 'Wie sich die Hacker Zugang zum Büronetzwerk verschafften, ist weiterhin unklar' and 'Den Standort der Kläranlage dürfe er aber nicht öffentlich machen'; it agrees with the body sentence.
- Brief verify_in_this_iteration: no process statement ('not read') remains in the two sourcing notes of this shard (vCenter, wastewater); the Trellix SSVC anchors belong to another shard.

### F11 Editorial / less-is-more flags

#1 · 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long · "sectors: [water, public-sector] ... **Exposure:** wastewater and other communal operators"
  (low confidence) The sourcing_note says the plant's 'operator type' is 'not stated', and 20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) only calls the source 'der Geschäftsführer der betroffenen Schweizer Kläranlage' and names communes as partners, never the plant's owner. The public-sector sector tag and 'communal operators' in the Exposure line therefore assert an operator type the entry itself says is unknown. Optional: write 'wastewater and other operators' in the Exposure line, or keep the tag and accept the inference.

### Verdict

CLEAN

Coverage: no missed angle found
Claims: 38 in scope, 38 with a verdict row (ok 36, unreadable 2)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-16/a-swiss-wastewater-treatment-plant-reports-a-months-long
  url_or_quote: "sectors: [water, public-sector] ... **Exposure:** wastewater and other communal operators"
  summary: "(low confidence) The sourcing_note says the plant's 'operator type' is 'not stated', and 20 Minuten (https://www.20min.ch/story/80-000-franken-schaden-man-ist-hilflos-hacker-greifen-schweizer-klaeranlage-an-103677542) only calls the source 'der Geschäftsführer der betroffenen Schweizer Kläranlage' and names communes as partners, never the plant's owner. The public-sector sector tag and 'communal operators' in the Exposure line therefore assert an operator type the entry itself says is unknown. Optional: write 'wastewater and other operators' in the Exposure line, or keep the tag and accept the inference."
```

## Retro

KB463535 (Broadcom Wolken KB) is a JS shell on extract, WebFetch and jina, so the TCP 9080 and vCenter-address clause stays unreadable every pass; an earlier run's deep-read note holds the sentences, and a cross-run cache of walled vendor KBs would settle it.
The scope listed a page-date question (techdocs release notes: JSON-LD datePublished 2026-12-14 against the printed 24 NOV 2026) only through the date tag; a dates line per page in the scope already helped.

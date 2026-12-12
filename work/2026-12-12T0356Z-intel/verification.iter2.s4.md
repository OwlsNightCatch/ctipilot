**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:02:35Z · ended_at=2026-12-12T05:08:34Z · duration_seconds=359

## Verification report: 2026-12-12T0356Z-intel (iter2.s4, role post-fix)

### Deltas

- 4 (Czech, T1190 vs body): confirmed fixed, Exposure and Detection now say the only reported vector is Deník N's unconfirmed source claim.
- 8 (Czech, IIS-hosted): confirmed fixed, 'IIS-hosted' no longer appears in Exposure.
- 12 (Czech, dropped impact facts): confirmed fixed, BleepingComputer's data-theft assessment and Klučka's registry statement and Novinky's restoration account are present and match the pages (new F13/F3 low-confidence items are about the Exposure and fire-service clauses, not these).
- 28 (Booba, AWP journalist): confirmed fixed, 'AWP's data journalist Simon Wolanin' matches Nau.ch.
- 29 (Fortinet, 'now carries'): confirmed fixed, 'as read on 2026-12-12 ... which the page does not date' matches the page (only '2026-12-09: Initial publication' is printed).
- 30, 31, 32 (Booba, 'communal'): confirmed fixed in title, summary, record summary and body (grep finds none); the registry description of incident:primarschule-wilen-booba-2026-12 still says 'Communal primary school', outside the entry file.
- 33 (Apache, Striga 'describes' and NCSC 'exploit is not public'): confirmed fixed, matches Striga's article text and NCSC-CH's 'that exploit is not public'.
- 34 (Apache, event_date): confirmed fixed, 2026-12-09 is the release date on Apache's page.
- 35 (Fortinet, backup wording): confirmed fixed, 'before the indicators were detected' matches 'restoring a backup taken before the IoC detection'.
- 37, 38 (Apache, mitigation scope and standalone mod_h2): confirmed fixed per NCSC-CH's mitigation lines and affected-products list.
- 39 (Booba, end of June vs end of July): confirmed fixed, Proven Data says late June 2026 and The Record says end of July.
- 40 (Fortinet, record summary narration): confirmed fixed, the summary states only what the advisory says.
- 41 (Booba, 'length bound'): partly fixed, the clause is gone but the record summary still narrates the title edit (F11 advisory, claim 4c5095765a).
- 42 (Booba, weekdays): acceptable, the section anchors the weekdays to the article's own 2026-12-11 date as Nau.ch prints them (Donnerstagmorgen, Mittwoch).

### F3 Citation does not support the claim

#3 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim 948b8a0f23 · "The fire service says its operational control systems and the 112 and 150 lines stayed up"
  (low confidence) POŽÁRY.cz states 'Systémy nezbytné pro operační řízení zůstaly funkční, stejně jako tísňové linky 150 a 112' in its own voice and attributes only the RescueNavigator point to its operator ('podle provozovatele'); it does not say the fire service said it. Write 'POŽÁRY.cz reports' or drop 'The fire service says'.
  class: attribution

### F11 Editorial / less-is-more flags

#1 · 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap · claim 4c5095765a · "The entry's title now describes the original water-plant case."
  The reader-facing record summary still narrates the entry's own title edit ('The entry's title now describes...'), which iteration 1 finding 41 asked to leave to the fields declaration (check 10d: an editorial trim is declared through `fields` only); only the 'length bound' clause was cut. Drop the sentence and keep what the Thurgau school report states.

### F13 Analytical link as fact

#2 · 2026-12-12/czech-interior-ministry-shuts-down-its-network-after · claim d9e4287b56 · "**Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office, and whose emergency-service tools depend on those registers."
  (low confidence) No cited page says the fire-service app or any emergency-service tool depends on the ministry's registers: POŽÁRY.cz says 'Systémy nezbytné pro operační řízení zůstaly funkční' and that RescueNavigator's operators suspended it preventively with 'Samotné systémy aplikace podle provozovatele napadeny nebyly'. Drop 'and whose emergency-service tools depend on those registers' or state it as an assumption (a precaution by the app's operators, not a reported dependency).
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found in this shard (Nau.ch also mentions an inside-it.ch report on 2026-12-09 of a ransomware attack on the Computerschule Bern, no store match; marginal for the constituency, left to s1's whole-run check)
Claims: 58 in scope, 58 with a verdict row (F13 1, F3 1, ok 56)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-11-29/booba-ransomware-water-plant-local-government-mdr-gap
  claim_id: 4c5095765a
  url_or_quote: "The entry's title now describes the original water-plant case."
  summary: "The reader-facing record summary still narrates the entry's own title edit ('The entry's title now describes...'), which iteration 1 finding 41 asked to leave to the fields declaration (check 10d: an editorial trim is declared through `fields` only); only the 'length bound' clause was cut. Drop the sentence and keep what the Thurgau school report states."
- code: F13
  category: analytical-link-as-fact
  class: scope
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: d9e4287b56
  url_or_quote: "**Exposure:** Public bodies whose identity, register and portal services sit on the same internal network as their back office, and whose emergency-service tools depend on those registers."
  summary: "(low confidence) No cited page says the fire-service app or any emergency-service tool depends on the ministry's registers: POŽÁRY.cz says 'Systémy nezbytné pro operační řízení zůstaly funkční' and that RescueNavigator's operators suspended it preventively with 'Samotné systémy aplikace podle provozovatele napadeny nebyly'. Drop 'and whose emergency-service tools depend on those registers' or state it as an assumption (a precaution by the app's operators, not a reported dependency)."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-12/czech-interior-ministry-shuts-down-its-network-after
  claim_id: 948b8a0f23
  url_or_quote: "The fire service says its operational control systems and the 112 and 150 lines stayed up"
  summary: "(low confidence) POŽÁRY.cz states 'Systémy nezbytné pro operační řízení zůstaly funkční, stejně jako tísňové linky 150 a 112' in its own voice and attributes only the RescueNavigator point to its operator ('podle provozovatele'); it does not say the fire service said it. Write 'POŽÁRY.cz reports' or drop 'The fire service says'."
```

## Retro

The ncsc-csh post recipe was the only way to read the NCSC-CH hub rows; the pages: block says fetch: fresh but names no recipe for them, so a hint in the block would save a call.
none otherwise: the per-page grep walk covered each page in one or two calls.

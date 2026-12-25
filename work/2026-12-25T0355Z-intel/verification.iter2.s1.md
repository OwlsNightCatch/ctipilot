**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T04:53:35Z · ended_at=2026-12-25T04:58:41Z · duration_seconds=306

## Verification report: 2026-12-25T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 10 (Adoptium, issue attribution): confirmed fixed; the source and body name SafeDep, the sourcing note is rewritten and the API notice is added (read with curl, HTTP 403 body carries the quoted words).
- 11 (pause scope): confirmed fixed; headline, summary, action and takeaway say apt installs, as the StepSecurity notice does.
- 12 (no-new-package bound): confirmed fixed; the summary limits it to the indexes StepSecurity checked at 16:15 UTC.
- 13 (official image hedge): confirmed fixed; 'no direct route was found'.
- 14 (probe uploads): confirmed fixed; matches the 13:13 to 13:52 timeline row.
- 15 (API offline): confirmed fixed and cited; only the undated wording of the summary remains (F11 below).
- 16 (SafeDep added): confirmed fixed; SafeDep's 18:20 UTC check and disclosure section support the clauses; multi-source and credibility 1 hold.
- 20 (BACS 'evening'): confirmed fixed.
- 21 (BACS 'received reports' and Keystone-SDA attribution): confirmed fixed against the BACS page of 24 November and the Keystone-SDA report of 16 December.
- 22 (Appenzell Ausserrhoden): confirmed fixed in summary, section and record summary; watson supports the 4 January 2027 end date.
- 27 (RailAway SBB affiliation): confirmed fixed; blue News states 'RailAway SA est une filiale des CFF'.
- 28 (stolen fields): confirmed fixed on headline, summary, body, takeaway and registry summary.
- 48 (CleverReach retitle, an s4 entry): spot check only; title, headline and registry name no longer say data theft, the registry key still reads cleverreach-data-theft-2026-12 (s4 owns it).
- 61 (CleverReach notice label, an s4 entry): spot check only; 'Auftragsverarbeitungs-Daten' is named with its gloss.
- Run record lines 553 and 564: both hold against the entries' verification values and sourcing notes, the SEPPmail page and the API notice; the TSM PDF reset one of three direct requests in this pass.

### F3 Citation does not support the claim

#1 · 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner · claim e09d24b7c2 · ""**Exposure:** People who bought through the RailAway web shop; SBB contacts those affected directly" vs https://www.swissinfo.ch/ger/datenleck-bei-railaway-trifft-rund-31%27000-kunden/92593997"
  (low confidence) The cited page says "Das Unternehmen informierte die Betroffenen direkt" (already done; "Das Unternehmen" can be read as SBB or RailAway), and the entry's other wire, blue News, names the sender: "RailAway a directement averti les clients concernés". The entry says SBB and puts it in the present. Fix: "RailAway has informed those affected directly", cited to blue News.
  class: attribution

### F11 Editorial / less-is-more flags

#2 · 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed · claim 8a07488ede · ""Adoptium has taken api.adoptium.net offline." vs https://api.adoptium.net/v3/info/available_releases"
  The notice reads "We have temporarily taken api.adoptium.net offline". The summary states a changeable status with neither "temporarily" nor a date, so it will read as current after the API is back. Fix: "As of 25 December, Adoptium had temporarily taken api.adoptium.net offline."
  class: modality

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 are not run on a post-fix pass)
Claims: 39 in scope, 39 with a verdict row (F3 1, ok 38)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-25/railaway-web-shop-data-theft-at-sbb-subsidiary-partner
  claim_id: "e09d24b7c2"
  url_or_quote: '"**Exposure:** People who bought through the RailAway web shop; SBB contacts those affected directly" vs https://www.swissinfo.ch/ger/datenleck-bei-railaway-trifft-rund-31%27000-kunden/92593997'
  summary: '(low confidence) The cited page says "Das Unternehmen informierte die Betroffenen direkt" (already done; "Das Unternehmen" can be read as SBB or RailAway), and the entry''s other wire, blue News, names the sender: "RailAway a directement averti les clients concernés". The entry says SBB and puts it in the present. Fix: "RailAway has informed those affected directly", cited to blue News.'
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-25/eclipse-temurin-adoptium-build-project-compromise-exposed
  claim_id: "8a07488ede"
  url_or_quote: '"Adoptium has taken api.adoptium.net offline." vs https://api.adoptium.net/v3/info/available_releases'
  summary: 'The notice reads "We have temporarily taken api.adoptium.net offline". The summary states a changeable status with neither "temporarily" nor a date, so it will read as current after the API is back. Fix: "As of 25 December, Adoptium had temporarily taken api.adoptium.net offline."'
```

## Retro

fetch_source.py --fresh extract fails on the Adoptium 403 notice after burning both jina rungs; only curl read the body.
The brief listed deltas 48 and 61, which sit on an s4 entry, so two passes may check them; filtering deltas by shard entries would avoid it.

**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:55:48Z · ended_at=2026-12-23T05:00:12Z · duration_seconds=264

## Verification report: 2026-12-23T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- #23 (BACS, Basel-Landschaft end date): confirmed fixed; OnlineReports gives only the 18 December start, no end date is stated in the section, summary or record.
- #24 (Mirth 'could'): confirmed fixed on title, summary and body; matches CSAF 'could login ... and create channels'.
- #25 (Mirth sector wording): confirmed fixed; CSAF states 'Worldwide' and 'Healthcare and Public Health', no unsupported hospital or data-integration claim remains.
- #29 (Mirth 'nobody created', date bound): confirmed fixed in body and action.
- #51 (Danfoss CCB statement): confirmed fixed; dated 2026-11-12 and the 'unpatched firmware' qualifier is gone.
- #52 (Danfoss 'registered together'): confirmed fixed on body, summary, section and record summary; matches Midnight Blue 'collectively registered as'.
- #53 (Danfoss name the 22 December revision): partly applied; main analysis names it, the Defender takeaway clause does not (F11 below).
- #54 (Danfoss update applies to every AK-SM 800A): confirmed fixed; actions[1] says 'exposed or not'.

### F8 Needs more research

#1 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · "Removed this fire from the Defender takeaway: 'while BSI asks operators to take internet-reachable devices offline and, on suspicion of compromise, to change all credentials' (BSI, 2026-11-17)"
  BSI says 'Bei Verdacht auf eine Kompromittierung sollten alle Zugangsdaten gewechselt werden.' The takeaway and actions now carry no credential change after a compromise, and actions[1] orders a factory reset and nothing about passwords (only older sections mention new passwords, for XWEB EVO and default passwords). Restore 'change all credentials on suspicion of compromise (BSI)' in the takeaway, trimming elsewhere if at the word bound.
  class: exploitation

### F11 Editorial / less-is-more flags

#2 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · "Defender takeaway: 'Update the AK-SM 800A to software 5.5.2, which Danfoss says fixes CVE-2026-129713 ([Danfoss, 2026-11-20](...dsa-2026-12-01/))'"
  Iteration 1 finding 53 named both main-text clauses; only the main-analysis one now says 'in its revision of 22 December'. The takeaway clause still reads as a November fix (the advisory's update log: '22 December,2026: Update'). Add 'since its 22 December revision' or similar.
  class: revision

### Verdict

NEEDS_FIXES (truth: 0, editorial: 1, advisory: 1)

Coverage: no missed angle found (shard s4; whole-run checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (ok 36)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  url_or_quote: 'Removed this fire from the Defender takeaway: ''while BSI asks operators to take internet-reachable devices offline and, on suspicion of compromise, to change all credentials'' (BSI, 2026-11-17)'
  summary: BSI says 'Bei Verdacht auf eine Kompromittierung sollten alle Zugangsdaten gewechselt werden.' The takeaway and actions now carry no credential change after a compromise, and actions[1] orders a factory reset and nothing about passwords (only older sections mention new passwords, for XWEB EVO and default passwords). Restore 'change all credentials on suspicion of compromise (BSI)' in the takeaway, trimming elsewhere if at the word bound.
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  url_or_quote: 'Defender takeaway: ''Update the AK-SM 800A to software 5.5.2, which Danfoss says fixes CVE-2026-129713 ([Danfoss, 2026-11-20](...dsa-2026-12-01/))'''
  summary: 'Iteration 1 finding 53 named both main-text clauses; only the main-analysis one now says ''in its revision of 22 December''. The takeaway clause still reads as a November fix (the advisory''s update log: ''22 December,2026: Update''). Add ''since its 22 December revision'' or similar.'
```

## Retro

Cheap pass: cached bodies covered every page; only the Mirth 13-hour interval needed a lookup beyond them (CVE publication time, since the CSAF's 06:00Z stamp is nominal).
Suggestion: print the CVE record's datePublished time (not only the date) in `fetch_source.py cve-record`, so hour-interval claims can be checked without a raw API call.

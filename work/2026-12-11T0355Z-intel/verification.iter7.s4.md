**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T06:35:44Z · ended_at=2026-12-11T06:41:03Z · duration_seconds=319

## Verification report: 2026-12-11T0355Z-intel (iter7.s4, role post-fix)

### Deltas

- 6 (Nestle sourcing_note 'are known through'): confirmed fixed; the sentence now reads 'Nestle's statements are known through BleepingComputer, Inside IT and Dow Jones, and the first two read the statement of 2026-12-10 differently on whether data left the company', which BleepingComputer (latest update confirms that data was stolen) and Inside IT (Einen Datenabfluss bestaetigt Nestle ebenfalls nicht ausdruecklich) support; no composition language left
- 8 (DGFiP priority high, declined): the entry is still priority high; re-raised as an advisory (low confidence) F16, not a verdict driver

### F11 Editorial / less-is-more flags

#1 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · "Fortinet's record lists it as not known to be exploited (summary); "Fortinet's advisory carries a \"Known Exploited\" field that reads No" (body); "so it is carried as a disputed claim" (sourcing_note); "so the flaw is carried as unconfirmed exploitation, not as exploited" (body)"
  The disputed exploitation field is a status of a living page that Fortinet can flip (the advisory prints only '2026-12-09: Initial publication' and was read 2026-12-11), yet the summary and body state it in the present tense with no 'as of <date>' (check 8); 'carried as' in the sourcing_note and body is composition-rationale phrasing for a reader-facing field (check 18). Suggest 'as of 2026-12-11, Fortinet's record lists ...' and 'treated as unconfirmed'. Advisory only.
  class: modality

### F16 Org-triage or priority miscalibration

#2 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "priority: high (event_date 2026-08-14, updated 2026-12-11 with the CNIL notice of 2026-12-10)"
  (low confidence) Read cold, a single-victim event dated 2026-08-14 (119 days before 2026-12-11) with no Swiss nexus and no decision inside 7 days beyond the regular cycle matches check 13's 'single-victim event older than 30 days' pattern for a `high`; the CNIL notice is a regulatory finding of control failures (no MFA, personal PCs, no segmentation, no alerting) rather than a new technique or an exposure with a 7-day decision. Repeat of an earlier advisory finding that the main agent declined; `notable` would fit the bar.

### Verdict

CLEAN

Coverage: no missed angle found (shard s4 scope; whole-run checks 19 and 20 belong to s1)
Claims: 42 in scope, 42 with a verdict row (ok 42)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: modality
  entry: 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path
  url_or_quote: Fortinet's record lists it as not known to be exploited (summary); "Fortinet's advisory carries a \"Known Exploited\" field that reads No" (body); "so it is carried as a disputed claim" (sourcing_note); "so the flaw is carried as unconfirmed exploitation, not as exploited" (body)
  summary: 'The disputed exploitation field is a status of a living page that Fortinet can flip (the advisory prints only ''2026-12-09: Initial publication'' and was read 2026-12-11), yet the summary and body state it in the present tense with no ''as of <date>'' (check 8); ''carried as'' in the sourcing_note and body is composition-rationale phrasing for a reader-facing field (check 18). Suggest ''as of 2026-12-11, Fortinet''s record lists ...'' and ''treated as unconfirmed''. Advisory only.'
- code: F16
  category: org-triage
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  url_or_quote: 'priority: high (event_date 2026-08-14, updated 2026-12-11 with the CNIL notice of 2026-12-10)'
  summary: (low confidence) Read cold, a single-victim event dated 2026-08-14 (119 days before 2026-12-11) with no Swiss nexus and no decision inside 7 days beyond the regular cycle matches check 13's 'single-victim event older than 30 days' pattern for a `high`; the CNIL notice is a regulatory finding of control failures (no MFA, personal PCs, no segmentation, no alerting) rather than a new technique or an exposure with a 7-day decision. Repeat of an earlier advisory finding that the main agent declined; `notable` would fit the bar.
```

## Retro

The NCSC-CH post 13337 cached body is the SPA dashboard shell, so every quote and clause cited to it needed a separate `fetch_source.py ncsc-csh post 13337` read; the scope's pages block could point to that recipe for hash-route security-hub URLs.
The scope's pages block omitted FG-IR-26-290 although a cves[] passage cites it; the cached body was found through `cached <URL>`.
none otherwise

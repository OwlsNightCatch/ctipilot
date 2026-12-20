**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T05:03:43Z · ended_at=2026-12-20T05:09:00Z · duration_seconds=317

## Verification report: 2026-12-20T0355Z-intel (iter3.s2, role post-fix)

### Deltas

- 6 (BTEE section 'samples'): confirmed fixed. The section says FrenchBreaches 'analysed a 43.7 MB archive'; the FMEP alert reads 'FrenchBreaches a analysé l'archive diffusée par les pirates, d'une taille de 43,7 Mo'.
- 7 (BTEE sourcing_note 'samples'): confirmed fixed. It now says 'later analysed the released archives', matching the FMEP, Kimai ('a analysé six fichiers de bases de données') and Cyberattaque.org ('a analysé une archive de 30,9 Mo') wording.
- 8 (BTEE record summary attribution): confirmed fixed. It reads 'archives ... that Ven0m attributes to the Swiss provider JM Contactless SA'; the FMEP, Kimai and Cyberattaque.org pages all give the attribution as Ven0m's claim ('Selon Ven0m', 'affirme').
- 9 (Quay gated KB 7149923): confirmed fixed. The article is no longer cited. The prerequisite rests on NCSC 13178 ('network access to Quay /keys endpoint, anonymous or any valid account'), persistence on NCSC ('Planted signing key persists across restarts and can delete legitimate instance keys'), the exposure sentence on the Red Hat CVE pages, and no removed clause survives anywhere in the entry.
- 10 (SIG length): partly fixed. The section is cut to 107 words and every clause holds against the 20 Minutes page; the entry is still about 290 words, left as an F11 advisory.

### F11 Editorial / less-is-more flags

#1 · 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data · "20 Minutes reports that SIG's first investigation shows data of 13,130 of its 225,000 customers was taken and, citing the Tribune de Genève, that the attackers would have exploited a flaw in an online form"
  Residual of the prior length finding: the entry is still about 290 words (185 in the main analysis, 107 in the update section, links collapsed) for a routine incident whose own primary names no vector or actor. The second 20 Minutes report carries one new count and two hedged relays. If priority stays routine, trim the main analysis (the Keystone-ATS and 20 Minutes relay sentences repeat the SIG notice) rather than the section. Advisory only; the section's facts all hold against the 20 Minutes page.
  class: count

### Verdict

CLEAN

Coverage: no missed angle found (shard s2 does not own the whole-run checks)
Claims: 29 in scope, 29 with a verdict row (ok 29)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: count
  entry: 2026-12-18/sig-geneva-s-public-utility-reports-theft-of-customer-data
  url_or_quote: "20 Minutes reports that SIG's first investigation shows data of 13,130 of its 225,000 customers was taken and, citing the Tribune de Genève, that the attackers would have exploited a flaw in an online form"
  summary: "Residual of the prior length finding: the entry is still about 290 words (185 in the main analysis, 107 in the update section, links collapsed) for a routine incident whose own primary names no vector or actor. The second 20 Minutes report carries one new count and two hedged relays. If priority stays routine, trim the main analysis (the Keystone-ATS and 20 Minutes relay sentences repeat the SIG notice) rather than the section. Advisory only; the section's facts all hold against the 20 Minutes page."
```

## Retro

The scope file's page-grouped pages: block and the per-claim passages made the Red Hat and FrenchBreaches pages one grep each; nothing slowed the pass.
The CSAF cached body is one 500 KB JSON line; a json.loads on product_status and remediations answered 'ten errata, Quay 5.0 and the mirror registry fixed' faster than grep. A recipe in the scope header for CSAF-VEX bodies would save a step.

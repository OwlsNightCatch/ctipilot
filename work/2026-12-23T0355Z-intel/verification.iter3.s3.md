**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T05:02:27Z · ended_at=2026-12-23T05:05:32Z · duration_seconds=185

## Verification report: 2026-12-23T0355Z-intel (iter3.s3, role post-fix)

### Deltas

- 20 (W3C action, POST bodies): confirmed fixed; the advisory's 'POST bodies as well as query strings' is in the action.
- 21 (W3C SimpleDocumentValidator): confirmed fixed in the body and matches the advisory; the action still names only the three web-service forms (advisory finding below).
- 22 (W3C verification): confirmed fixed; single-source-victim, sourcing_note matches what the two pages carry.
- 23 (Grafana 'It'): the referent is now named, but the sentence says SQL expressions are 'fixed' (advisory finding below).
- 27 (CAREL section steps): confirmed fixed; preserve, restrict, contact and export steps are in the section (site-operations condition dropped, advisory finding below).
- 30 (CAREL action sentence): confirmed fixed.

### F11 Editorial / less-is-more flags

#1 · 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption · claim dae28b8470 · "summary: 'SQL expressions are on by default from 13.1.0 and fixed in the 2026-12-22 releases from 12.4.18 to 13.4.1; no exploitation is reported.'"
  The iteration 2 fix (It -> SQL expressions) left one subject for both verbs, so the sentence now says the SQL expressions feature is fixed, not the flaw (the page: 'SQL expressions are enabled by default from Grafana 13.1.0'). Write 'SQL expressions are on by default from 13.1.0; the flaw is fixed in the 2026-12-22 releases from 12.4.18 to 13.4.1, and no exploitation is reported as of that date'.
  class: fix

#2 · 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable · claim 42597bfa90 · "actions[0]: 'on signs of compromise preserve the evidence, restrict network access, contact psirt@carel.com'; section 2026-12-23T04:28:22Z: 'to preserve the evidence, restrict network access, contact psirt@carel.com'"
  CAREL's sentence is 'preserve the evidence, restrict network access in coordination with site operations and contact psirt@carel.com'. Both surfaces drop the coordination condition, which matters on a refrigeration plant supervisor. Add 'in coordination with site operations' after 'restrict network access' in the action and the section.
  class: scope

#3 · 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable · "**Detection:** ... 'and set point, schedule or alarm changes nobody made.'"
  'changes nobody made' reads as changes that never happened (the same wording the previous pass had corrected on another entry); the line was rewritten this fire. Write 'changes nobody authorised'.

#4 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim b64a7ab5b1 · "actions[0]: 'Find every Nu HTML Checker run as a web service (servlet, vnu.war or Docker image) and upgrade it to 26.12.22'"
  The body and the advisory also name wrappers as affected ('a service that hands untrusted schema URLs to the CLI, or to `SimpleDocumentValidator`, is affected the same way'); the action's parenthetical limits the search to the three web-service forms. Add 'and any service that passes untrusted schema URLs to vnu or SimpleDocumentValidator'.
  class: actions

### Verdict

CLEAN

Coverage: no missed angle check: whole-run checks 19 and 20 belong to shard s1
Claims: 39 in scope, 39 with a verdict row (ok 39)

### Findings summary (machine-readable)

```yaml
- code: "F11"
  category: "editorial-advisory"
  class: "fix"
  entry: "2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption"
  claim_id: "dae28b8470"
  url_or_quote: "summary: 'SQL expressions are on by default from 13.1.0 and fixed in the 2026-12-22 releases from 12.4.18 to 13.4.1; no exploitation is reported.'"
  summary: "The iteration 2 fix (It -> SQL expressions) left one subject for both verbs, so the sentence now says the SQL expressions feature is fixed, not the flaw (the page: 'SQL expressions are enabled by default from Grafana 13.1.0'). Write 'SQL expressions are on by default from 13.1.0; the flaw is fixed in the 2026-12-22 releases from 12.4.18 to 13.4.1, and no exploitation is reported as of that date'."
- code: "F11"
  category: "editorial-advisory"
  class: "scope"
  entry: "2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable"
  claim_id: "42597bfa90"
  url_or_quote: "actions[0]: 'on signs of compromise preserve the evidence, restrict network access, contact psirt@carel.com'; section 2026-12-23T04:28:22Z: 'to preserve the evidence, restrict network access, contact psirt@carel.com'"
  summary: "CAREL's sentence is 'preserve the evidence, restrict network access in coordination with site operations and contact psirt@carel.com'. Both surfaces drop the coordination condition, which matters on a refrigeration plant supervisor. Add 'in coordination with site operations' after 'restrict network access' in the action and the section."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable"
  url_or_quote: "**Detection:** ... 'and set point, schedule or alarm changes nobody made.'"
  summary: "'changes nobody made' reads as changes that never happened (the same wording the previous pass had corrected on another entry); the line was rewritten this fire. Write 'changes nobody authorised'."
- code: "F11"
  category: "editorial-advisory"
  class: "actions"
  entry: "2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code"
  claim_id: "b64a7ab5b1"
  url_or_quote: "actions[0]: 'Find every Nu HTML Checker run as a web service (servlet, vnu.war or Docker image) and upgrade it to 26.12.22'"
  summary: "The body and the advisory also name wrappers as affected ('a service that hands untrusted schema URLs to the CLI, or to `SimpleDocumentValidator`, is affected the same way'); the action's parenthetical limits the search to the three web-service forms. Add 'and any service that passes untrusted schema URLs to vnu or SimpleDocumentValidator'."
```

## Retro

The CAREL PDF's cached .extract.txt is raw PDF bytes, so the scope passages for it are garbage and the --grep output needs the .pdf.txt copy; decoding the PDF text into the extract body would save a call or two.

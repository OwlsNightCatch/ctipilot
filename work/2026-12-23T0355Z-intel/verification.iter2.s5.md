**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-23T04:55:48Z · ended_at=2026-12-23T04:59:11Z · duration_seconds=203

## Verification report: 2026-12-23T0355Z-intel (iter2.s5, role post-fix)

### Deltas

- #15 confirmed fixed: 12.4.18 and 13.0.16 release pages each list 'Security: Fix CVE-2026-142621', released 2026-12-22; fields, summary range and sources carry them
- #16 confirmed fixed: 'could' on title, headline, summary and body
- #17 confirmed fixed: verification single-source
- #18 confirmed fixed: T1499.004 mapped
- #19 declined, accepted: advisory states SQL expressions default on from 13.1.0 and the anonymous-Viewer route; priority notable stands
- #41 to #43 confirmed fixed: 'a number of' and 'copied or read' in summary, body and registry text
- #44 confirmed fixed: 'an attacker'
- #45 confirmed fixed: takeaway states the two alternatives
- #46 confirmed fixed: rotation limited to reachable instances, 'presets file'; a separate gap in the same action (POST bodies) is raised below
- #47 confirmed fixed: illustration removed
- #48 confirmed fixed: reliability B
- #49 confirmed fixed: databases and phishing/bank-detail warning added, both on the W3C page
- #50 confirmed fixed: T1059, T1078 mapped
- #64 confirmed fixed: sourcing note matches the pages (SRF sda plus own authors, watson hkl/awp/sda, Aargauer Politik reprint)
- #65 confirmed fixed: 'no further signs', 'details such as' in summary, record and section
- #68 confirmed fixed: no translation labels on paraphrase

### F8 Needs more research

#2 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · "body: 'the command-line checker is not affected by itself, but a service that passes untrusted schema URLs to it is' :: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  The advisory's sentence is 'a service that hands untrusted schema URLs to the CLI, or to SimpleDocumentValidator, is affected the same way'. The entry omits the library class, so an application that embeds the validator (no servlet, no CLI) reads as unaffected; neither Exposure nor the action catches it. Write 'passes untrusted schema URLs to it, or to the library class SimpleDocumentValidator, is'.
  class: scope

### F11 Editorial / less-is-more flags

#4 · 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption · "summary: 'could crash Grafana and could use it to run code. It is enabled by default from 13.1.0'"
  'It' follows 'run code' and reads as the attack being enabled by default; the page says 'SQL expressions are enabled by default from Grafana 13.1.0'. Write 'SQL expressions are on by default from 13.1.0'.

### F12 Single-source item without its flag

#3 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim bfc2af674b · "verification: multi-source; sourcing_note: 'The intrusion rests on W3C's own report'"
  (low confidence) The second source is the checker project's advisory, which mentions neither W3C nor an intrusion (0 hits for W3C on its raw page), so the incident itself has one source, the victim. It does describe the flaw W3C names, so multi-source is arguable; otherwise set single-source-victim.

### F18 Action-item discipline

#1 · 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code · claim 713bc91a24 · "actions[0]: 'or until then keep it from untrusted clients or have a reverse proxy reject schema and preset values not in the presets file' :: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  The advisory says the proxy rule 'has to cover POST bodies as well as query strings: The checker's form posts both parameters as multipart/form-data fields'. The action drops that condition, so a rule built from it alone would filter query strings only and leave the flaw reachable. The Defender takeaway has it; append 'in query strings and POST bodies' to the action.
  class: actions

### Verdict

NEEDS_FIXES (truth: 0, editorial: 2, advisory: 2)

Coverage: no missed angle found (shard s5; whole-run checks belong to s1)
Claims: 36 in scope, 36 with a verdict row (F12 1, F18 1, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "713bc91a24"
  url_or_quote: "actions[0]: 'or until then keep it from untrusted clients or have a reverse proxy reject schema and preset values not in the presets file' :: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  summary: "The advisory says the proxy rule 'has to cover POST bodies as well as query strings: The checker's form posts both parameters as multipart/form-data fields'. The action drops that condition, so a rule built from it alone would filter query strings only and leave the flaw reachable. The Defender takeaway has it; append 'in query strings and POST bodies' to the action."
- code: F8
  category: needs-more-research
  class: scope
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  url_or_quote: "body: 'the command-line checker is not affected by itself, but a service that passes untrusted schema URLs to it is' :: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr"
  summary: "The advisory's sentence is 'a service that hands untrusted schema URLs to the CLI, or to SimpleDocumentValidator, is affected the same way'. The entry omits the library class, so an application that embeds the validator (no servlet, no CLI) reads as unaffected; neither Exposure nor the action catches it. Write 'passes untrusted schema URLs to it, or to the library class SimpleDocumentValidator, is'."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code
  claim_id: "bfc2af674b"
  url_or_quote: "verification: multi-source; sourcing_note: 'The intrusion rests on W3C's own report'"
  summary: "(low confidence) The second source is the checker project's advisory, which mentions neither W3C nor an intrusion (0 hits for W3C on its raw page), so the incident itself has one source, the victim. It does describe the flaw W3C names, so multi-source is arguable; otherwise set single-source-victim."
- code: F11
  category: editorial-advisory
  entry: 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption
  url_or_quote: "summary: 'could crash Grafana and could use it to run code. It is enabled by default from 13.1.0'"
  summary: "'It' follows 'run code' and reads as the attack being enabled by default; the page says 'SQL expressions are enabled by default from Grafana 13.1.0'. Write 'SQL expressions are on by default from 13.1.0'."
```

## Retro

Cost was low: every page was cached. The one extra step was grepping a 1.2 MB raw Grafana page only to learn it lists no fixed versions.
A scope note saying which cited page states a fixed version (the release notes, not the advisory) would save that call.

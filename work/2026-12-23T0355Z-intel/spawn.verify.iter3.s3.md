# Brief verify.iter3.s3: cold-reader verification, iteration 3, role post-fix

Written by `tools/claim_ledger.py` (v4.45). The main agent adds the deltas of a post-fix pass and any note the gate cannot give, below.

- Run id: 2026-12-23T0355Z-intel
- Iteration: 3, role: post-fix (the changed claims, the remediated entries, the defect classes the previous pass found and a seeded sample (the scope file's `why` says which)). Scope file: work/2026-12-23T0355Z-intel/scope.iter3.s3.yaml. Write verification.iter3.s3.claims.yaml, verification.iter3.s3.findings.yaml and verification.iter3.s3.notes.yaml under work/2026-12-23T0355Z-intel/ and close with `python3 tools/verify_close.py 2026-12-23T0355Z-intel iter3.s3` in the same call: it renders the report and prints the lines you return.
- New entries:
  - entries/2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption.md
  - entries/2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code.md
- Updated entries (check this fire's section and every field its record names, and that the record summary states what the section states). One call writes every review: `python3 tools/entry_record.py review <id> --run-id 2026-12-23T0355Z-intel --diff --out work/2026-12-23T0355Z-intel/verify.iter3.s3.review.<k>.md` per entry, then Read each file whole, once (current state, folded history and this fire's word diff):
  - entries/2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable.md (update, fields actions, body, confidence, cves, evidence, sources, sourcing_note, summary, verification)
- Run record: runs/2026-12-23/2026-12-23T0355Z-intel.md belongs to shard s1 (its notes and the whole-run checks 19 and 20). Open it only for a fact one of your claims rests on.
- Gate result (check_run.py 2026-12-23T0355Z-intel --pre-verify at 2026-12-23T05:01:52Z):
  - PASS quote-literal: 21 evidence quote(s) found verbatim on their cited page
  - PASS quote-literal: 1 quote(s) not machine-checkable, no direct transport read the page (2026-12-23/cve-2026-146670-evidian-web-access-manager-unauthenticated: https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-165033), so the verifier checks these by hand
  - PASS citation-cve: 13 CVE mention(s) found on the page their clause cites
  - PASS citation-tokens: 62 date/version/CVSS token(s) found on the page their clause cites
  - PASS field-tokens: 49 version(s) and score(s) in fix fields found on the entry's cited pages
  - PASS source-date: 21 source date(s) match the publication date their page marks; 18 page(s) mark none; 9 not in the cache
  - summary: 72 pass · 3 warn · 0 fail
- Dedup context: `python3 tools/coverage_lookup.py check 2026-12-23T0355Z-intel <CVE|name|URL>`.
- Previous findings and the remediation applied: work/2026-12-23T0355Z-intel/verification.iter2*.findings.yaml and work/2026-12-23T0355Z-intel/remediation.iter2.txt (check each fix first).

## Deltas

Iteration 2 findings on this brief's entries, numbered as in remediation.iter2.txt, each with the decision recorded there. Check every applied fix against its cited passage before you walk the scope.

- 20. F18 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The advisory says the proxy rule 'has to cover POST bodies as well as query strings: The checker's form posts both parameters as multipart/form-data fields'. The action drops that condition, so a rule built from it alone would filter query… | applied: query strings and POST bodies
- 21. F8 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: The advisory's sentence is 'a service that hands untrusted schema URLs to the CLI, or to SimpleDocumentValidator, is affected the same way'. The entry omits the library class, so an application that embeds the validator (no servlet, no CLI… | applied: SimpleDocumentValidator added
- 22. F12 2026-12-23/w3c-breach-through-the-nu-html-checker-unauthenticated-code: (low confidence) The second source is the checker project's advisory, which mentions neither W3C nor an intrusion (0 hits for W3C on its raw page), so the incident itself has one source, the victim. It does describe the flaw W3C names, so… | applied: single-source-victim
- 23. F11 2026-12-23/cve-2026-142621-grafana-sql-expressions-memory-corruption: 'It' follows 'run code' and reads as the attack being enabled by default; the page says 'SQL expressions are enabled by default from Grafana 13.1.0'. Write 'SQL expressions are on by default from 13.1.0'. | applied: SQL expressions named
- 27. F8 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: Delta 63 was applied to the action, takeaway, Detection and record summary but not to the section, which still gives the short procedure. CAREL orders 'preserve the evidence, restrict network access ... and contact psirt@carel.com', then e… | applied: preserve and export steps in the section
- 30. F11 2026-12-22/cve-2026-149358-carel-boss-hvac-r-supervisors-predictable: Garbled after the fix: logs cannot be 'preserved for unexpected logins', and 'again' refers to a first review the sentence never orders, although CAREL says 'Before updating, review and preserve the device logs'. Write 'reviewing and prese… | applied: sentence repaired

## Notes from the main agent

None.
